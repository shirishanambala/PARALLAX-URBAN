"""Spatial facts for the single study area, computed from the project's existing GIS files.

Reads (never writes): OSM road lines and the study-area-filtered APSDMA flood layers.
Important, verified property of the current data: the Krishna flood-area and reservoir
flood-zone polygons do NOT cover the study area (nearest edge is more than a kilometre
away); only the documented Budameru 2024 breach point lies inside it. This module
therefore reports distances and "proximity", never "exposure".
"""

from __future__ import annotations

import functools
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from ..core import geo, study_area
from ..core.config import PROJECT_ROOT

OSM_DIR = PROJECT_ROOT / "data" / "processed" / "osm"
FLOOD_DIR = PROJECT_ROOT / "data" / "processed" / "flood" / "apsdma"

HAZARD_LAYERS = {
    "krishna_flood_areas": "Krishna flood areas (APSDMA)",
    "reservoir_flood_zones": "Reservoir flood zones (APSDMA)",
}
BREACH_LAYER = "budameru_breaches_2024"


@dataclass(frozen=True)
class Road:
    osm_id: str
    name: Optional[str]
    highway: str
    coords: Tuple[Tuple[float, float], ...]
    length_m: float


def _load_features(path: Path) -> List[dict]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as handle:
        return json.load(handle).get("features", [])


def _rect_edges() -> List[Tuple[Tuple[float, float], Tuple[float, float]]]:
    b = study_area.BBOX
    c = [(b["min_lon"], b["min_lat"]), (b["max_lon"], b["min_lat"]), (b["max_lon"], b["max_lat"]), (b["min_lon"], b["max_lat"])]
    return [(c[i], c[(i + 1) % 4]) for i in range(4)]


def _segments_cross(a, b, c, d) -> bool:
    def orient(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    return (o1 * o2 < 0) and (o3 * o4 < 0)


def _segment_distance_m(a, b, c, d) -> float:
    """Distance between segments ab and cd in metres (0 if they cross)."""
    if _segments_cross(a, b, c, d):
        return 0.0
    best = float("inf")
    for p, (s0, s1) in ((a, (c, d)), (b, (c, d)), (c, (a, b)), (d, (a, b))):
        dist, _, _ = geo.point_segment(p[1], p[0], s0, s1)
        best = min(best, dist)
    return best


class SpatialFacts:
    def __init__(self, osm_dir: Path = OSM_DIR, flood_dir: Path = FLOOD_DIR):
        self.osm_dir = osm_dir
        self.flood_dir = flood_dir
        self.roads: List[Road] = []
        for feature in _load_features(osm_dir / "ajit_singh_nagar_lines.geojson"):
            props = feature.get("properties", {})
            geometry = feature.get("geometry") or {}
            if not props.get("highway") or geometry.get("type") != "LineString":
                continue
            coords = tuple((float(c[0]), float(c[1])) for c in geometry["coordinates"])
            if len(coords) < 2:
                continue
            self.roads.append(Road(str(props.get("osm_id")), props.get("name") or None, props["highway"],
                                   coords, geo.polyline_length_m(coords)))
        self.total_length_m = sum(r.length_m for r in self.roads)
        self._parking_count: Optional[int] = None

        self.hazard: Dict[str, List[dict]] = {}
        for layer in HAZARD_LAYERS:
            features = _load_features(flood_dir / f"{layer}_filtered.geojson")
            self.hazard[layer] = [f["geometry"] for f in features if f.get("geometry")]
        self.breach_points: List[dict] = []
        for feature in _load_features(flood_dir / f"{BREACH_LAYER}_filtered.geojson"):
            geometry = feature.get("geometry") or {}
            if geometry.get("type") == "Point":
                lon, lat = geometry["coordinates"][:2]
                props = feature.get("properties", {})
                self.breach_points.append({
                    "latitude": lat, "longitude": lon,
                    "label": props.get("snippet") or props.get("name") or "Documented 2024 Budameru breach point",
                })

    # ---------------------------------------------------------------- parking
    def parking_feature_count(self) -> int:
        """Number of OSM features (lines, points, polygons) tagged as parking. Computed once."""
        if self._parking_count is None:
            total = 0
            for name in ("lines", "points", "multipolygons"):
                for feature in _load_features(self.osm_dir / f"ajit_singh_nagar_{name}.geojson"):
                    if "parking" in json.dumps(feature.get("properties", {})).lower():
                        total += 1
            self._parking_count = total
        return self._parking_count

    # ------------------------------------------------------------------ roads
    def road_class_counts(self) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for road in self.roads:
            counts[road.highway] = counts.get(road.highway, 0) + 1
        return counts

    def named_roads(self) -> List[dict]:
        """Distinct road names with segment counts and total length (for closure assumptions)."""
        grouped: Dict[str, dict] = {}
        for road in self.roads:
            if road.name:
                g = grouped.setdefault(road.name.lower(), {"name": road.name, "segments": 0, "length_m": 0.0, "highway": road.highway})
                g["segments"] += 1
                g["length_m"] += road.length_m
        return sorted(({**g, "length_m": round(g["length_m"], 1)} for g in grouped.values()), key=lambda g: g["name"].lower())

    def roads_within(self, lat: float, lon: float, radius_m: float) -> List[Tuple[Road, float]]:
        hits = []
        for road in self.roads:
            d = geo.min_distance_to_polyline_m(lat, lon, road.coords)
            if d <= radius_m:
                hits.append((road, d))
        return sorted(hits, key=lambda h: h[1])

    @staticmethod
    def summarize(hits: Sequence[Tuple[Road, float]]) -> dict:
        classes: Dict[str, int] = {}
        for road, _ in hits:
            classes[road.highway] = classes.get(road.highway, 0) + 1
        return {
            "segments": len(hits),
            "length_km": round(sum(r.length_m for r, _ in hits) / 1000.0, 1),
            "by_class": classes,
        }

    def closure_impact(self, names: Sequence[str]) -> dict:
        wanted = {n.strip().lower(): n.strip() for n in names if n and n.strip()}
        matched: Dict[str, dict] = {}
        removed = 0.0
        segments = []
        for road in self.roads:
            if road.name and road.name.lower() in wanted:
                m = matched.setdefault(road.name, {"name": road.name, "segments": 0, "length_m": 0.0})
                m["segments"] += 1
                m["length_m"] += road.length_m
                removed += road.length_m
                segments.append(road)
        unmatched = [orig for key, orig in wanted.items() if key not in {m.lower() for m in matched}]
        return {
            "matched": [{**m, "length_m": round(m["length_m"], 1)} for m in matched.values()],
            "unmatched": unmatched,
            "removed_length_km": round(removed / 1000.0, 2),
            "removed_segments": len(segments),
            "network_length_km": round(self.total_length_m / 1000.0, 2),
            "share_of_network_pct": round(100.0 * removed / self.total_length_m, 2) if self.total_length_m else 0.0,
            "segments": segments,
        }

    # ---------------------------------------------------------------- hazards
    def hazard_for_point(self, lat: float, lon: float) -> Dict[str, dict]:
        out: Dict[str, dict] = {}
        for layer, geometries in self.hazard.items():
            if not geometries:
                out[layer] = {"features": 0, "inside": False, "nearest_m": None, "nearest_point": None}
                continue
            inside = any(geo.point_in_geometry(lat, lon, g) for g in geometries)
            dist, nlon, nlat = geo.nearest_edge(lat, lon, geometries)
            out[layer] = {
                "features": len(geometries),
                "inside": inside,
                "nearest_m": 0.0 if inside else round(dist, 0),
                "nearest_point": {"latitude": nlat, "longitude": nlon},
            }
        return out

    def hazard_for_study_area(self) -> Dict[str, dict]:
        """Distance from each hazard layer to the study-area box (exact, edge-to-edge)."""
        rect = _rect_edges()
        out: Dict[str, dict] = {}
        for layer, geometries in self.hazard.items():
            if not geometries:
                out[layer] = {"features": 0, "overlaps_study_area": False, "nearest_m": None}
                continue
            overlaps = False
            best = float("inf")
            for geometry in geometries:
                for a, b in geo.polygon_edges(geometry):
                    if (study_area.in_bbox(a[1], a[0]) or study_area.in_bbox(b[1], b[0])):
                        overlaps = True
                        best = 0.0
                        break
                    for c, d in rect:
                        dist = _segment_distance_m(a, b, c, d)
                        if dist < best:
                            best = dist
                    if best == 0.0:
                        overlaps = True
                        break
                if overlaps:
                    break
            # A polygon could also fully contain the box without any edge touching it.
            if not overlaps:
                corner = (study_area.BBOX["min_lat"], study_area.BBOX["min_lon"])
                if any(geo.point_in_geometry(corner[0], corner[1], g) for g in geometries):
                    overlaps, best = True, 0.0
            out[layer] = {"features": len(geometries), "overlaps_study_area": overlaps,
                          "nearest_m": 0.0 if overlaps else round(best, 0)}
        return out

    def breach_for_point(self, lat: float, lon: float) -> Optional[dict]:
        if not self.breach_points:
            return None
        best = min(self.breach_points, key=lambda p: geo.dist_m(lat, lon, p["latitude"], p["longitude"]))
        return {**best, "distance_m": round(geo.dist_m(lat, lon, best["latitude"], best["longitude"]), 0),
                "inside_study_area": study_area.in_bbox(best["latitude"], best["longitude"])}


@functools.lru_cache(maxsize=1)
def get_spatial_facts() -> SpatialFacts:
    return SpatialFacts()


def clear_spatial_cache() -> None:
    get_spatial_facts.cache_clear()
