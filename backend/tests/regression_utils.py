"""Shared helpers for the existing-API regression test and its baseline recorder.

The baseline was recorded from the ORIGINAL, unmodified backend. Only differences that
are intentional and documented are tolerated (see IGNORE_PATHS):
  /                                   two ADDED keys (auth_endpoints, intelligence_endpoints)
  /api/prediction/models              data_used (row count grows with the extended rainfall series)
  persistence / moving-average        data_provenance.data_file (now names the extended CSV)
Everything else must be byte-for-byte equal once timestamps and absolute paths are removed.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any

TIME_KEYS = ("timestamp", "retrieved_at", "generated_at", "last_updated", "verification_date", "query_time")

IGNORE_PATHS = {
    "/": ["auth_endpoints", "intelligence_endpoints"],
    "/api/prediction/models": ["data_used"],
    "/api/prediction/rainfall/persistence?date=2024-12-31": ["data_provenance.data_file"],
    "/api/prediction/rainfall/moving-average?date=2024-12-31&window_days=7": ["data_provenance.data_file"],
}

URLS = [
    "/", "/health",
    "/api/flood/overview", "/api/flood/river-levels", "/api/flood/alerts", "/api/flood/extent", "/api/flood/history",
    "/api/flood/local/summary", "/api/flood/local/layer/krishna_flood_areas", "/api/flood/local/layer/budameru_breaches_2024",
    "/api/traffic/overview", "/api/traffic/road-network", "/api/traffic/flood-events", "/api/traffic/live-status",
    "/api/parking/overview", "/api/parking/data-structure", "/api/parking/events", "/api/parking/locations",
    "/api/parking/availability", "/api/parking/summary",
    "/api/events/", "/api/events/overview", "/api/events/dasara-2026",
    "/api/osm/roads", "/api/osm/buildings", "/api/osm/points", "/api/osm/summary",
    "/api/prediction/rainfall/persistence?date=2024-12-31",
    "/api/prediction/rainfall/moving-average?date=2024-12-31&window_days=7",
    "/api/prediction/rainfall/concern?rainfall_mm=120", "/api/prediction/rainfall/concern?rainfall_mm=30",
    "/api/prediction/evaluation/persistence", "/api/prediction/evaluation/moving-average",
    "/api/prediction/evaluation/comparison", "/api/prediction/models",
]


def _drop(obj: Any, dotted: str) -> None:
    head, _, rest = dotted.partition(".")
    if isinstance(obj, dict) and head in obj:
        if rest:
            _drop(obj[head], rest)
        else:
            del obj[head]


def _clean(obj: Any, root: str) -> Any:
    if isinstance(obj, dict):
        return {k: _clean(v, root) for k, v in obj.items() if not any(t in k.lower() for t in TIME_KEYS)}
    if isinstance(obj, list):
        return [_clean(v, root) for v in obj]
    if isinstance(obj, str):
        return obj.replace("\\", "/").replace(root, "<ROOT>")
    return obj


def normalize_and_hash(url: str, body: Any, project_root: str) -> tuple[list | None, str]:
    root = str(project_root).replace("\\", "/")
    cleaned = _clean(json.loads(json.dumps(body, default=str)), root)
    for dotted in IGNORE_PATHS.get(url, []):
        _drop(cleaned, dotted)
    keys = sorted(cleaned.keys()) if isinstance(cleaned, dict) else None
    digest = hashlib.sha256(json.dumps(cleaned, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    return keys, digest
