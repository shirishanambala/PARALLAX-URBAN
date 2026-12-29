"""
OSM Data API Routes for PARALLAX-URBAN
Serves the processed OSM GeoJSON datasets used by the Digital Twin map.

Changes from the original version:
- File lookup is checked and reported (the 404 message names the exact path that was expected).
- Each file is validated as a GeoJSON FeatureCollection before it is served.
- Parsed data is cached in memory (re-read automatically when the file changes) and sent as a
  pre-serialised response, which avoids re-encoding tens of thousands of features on every request.
- /summary reports each dataset separately instead of failing completely when one file is missing.
- "timestamp" is now the file's modification date instead of a hard-coded string.
Response shape ({success, data, source, timestamp, features_count}) is unchanged.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

router = APIRouter(prefix="/api/osm", tags=["OSM"])

# <project root>/backend/app/routes/osm.py -> parents[3] is the project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]
BACKEND_ROOT = Path(__file__).resolve().parents[2]

# Look in the project-level data folder first, then in backend/data
DATA_DIRS = [
    PROJECT_ROOT / "data" / "processed" / "osm",
    BACKEND_ROOT / "data" / "processed" / "osm",
]

DATASETS = {
    "roads": {"file": "ajit_singh_nagar_lines.geojson", "geometry_type": "LineString"},
    "buildings": {"file": "ajit_singh_nagar_multipolygons.geojson", "geometry_type": "Polygon"},
    "points": {"file": "ajit_singh_nagar_points.geojson", "geometry_type": "Point"},
}

_cache: dict = {}


def _resolve(name: str) -> Path:
    filename = DATASETS[name]["file"]
    for directory in DATA_DIRS:
        candidate = directory / filename
        if candidate.is_file():
            return candidate
    return DATA_DIRS[0] / filename  # primary location, used in the error message


def _load(name: str) -> dict:
    """Return {path, mtime, count, body} for a dataset, raising HTTPException on any problem."""
    path = _resolve(name)
    if not path.is_file():
        raise HTTPException(
            status_code=404,
            detail=f"OSM {name} file not found. Expected at: {path}",
        )

    mtime = path.stat().st_mtime
    hit = _cache.get(name)
    if hit and hit["path"] == path and hit["mtime"] == mtime:
        return hit

    try:
        with open(path, "r", encoding="utf-8") as f:
            geojson = json.load(f)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=500, detail=f"OSM {name} file is not valid JSON: {e}")
    except OSError as e:
        raise HTTPException(status_code=500, detail=f"OSM {name} file could not be read: {e}")

    if not isinstance(geojson, dict) or not isinstance(geojson.get("features"), list):
        raise HTTPException(
            status_code=500,
            detail=f"OSM {name} file is not a GeoJSON FeatureCollection (missing 'features' list).",
        )

    count = len(geojson["features"])
    payload = {
        "success": True,
        "data": geojson,
        "source": "OpenStreetMap",
        "timestamp": datetime.fromtimestamp(mtime, tz=timezone.utc).date().isoformat(),
        "features_count": count,
    }
    entry = {
        "path": path,
        "mtime": mtime,
        "count": count,
        "body": json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
    }
    _cache[name] = entry
    return entry


def _serve(name: str) -> Response:
    return Response(content=_load(name)["body"], media_type="application/json")


@router.get("/roads")
def get_osm_roads():
    """OSM line features (roads, railways, waterways) as GeoJSON."""
    return _serve("roads")


@router.get("/buildings")
def get_osm_buildings():
    """OSM polygon features (building footprints and other areas) as GeoJSON."""
    return _serve("buildings")


@router.get("/points")
def get_osm_points():
    """OSM points of interest as GeoJSON."""
    return _serve("points")


@router.get("/summary")
def get_osm_summary():
    """Status and feature counts for each OSM dataset. One broken file does not hide the others."""
    datasets = {}
    total = 0
    for name, meta in DATASETS.items():
        path = _resolve(name)
        try:
            entry = _load(name)
            datasets[name] = {
                "status": "available",
                "features_count": entry["count"],
                "geometry_type": meta["geometry_type"],
                "file_path": str(path),
            }
            total += entry["count"]
        except HTTPException as e:
            datasets[name] = {
                "status": "error",
                "error": e.detail,
                "features_count": 0,
                "geometry_type": meta["geometry_type"],
                "file_path": str(path),
            }

    return {
        "success": all(d["status"] == "available" for d in datasets.values()),
        "source": "OpenStreetMap",
        "datasets": datasets,
        "total_features": total,
    }
