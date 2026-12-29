"""The single PARALLAX-URBAN study area: Ajit Singh Nagar, Vijayawada.

These numbers mirror FloodService.BBOX and the project's spatial validation summary
(a test asserts they stay identical). There is exactly one study area.
"""

from __future__ import annotations

import math

NAME = "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India"
SHORT_NAME = "Ajit Singh Nagar, Vijayawada"
BBOX = {
    "min_lon": 80.6304977,
    "min_lat": 16.5294512,
    "max_lon": 80.6504977,
    "max_lat": 16.5494512,
}
CENTER = {"latitude": 16.5394512, "longitude": 80.6404977}
AREA_KM2 = 4.8
BOUNDARY_NOTE = "OSM neighbourhood node bounding box (not an official administrative boundary)"


def in_bbox(lat: float, lon: float) -> bool:
    return BBOX["min_lat"] <= lat <= BBOX["max_lat"] and BBOX["min_lon"] <= lon <= BBOX["max_lon"]


def distance_to_bbox_m(lat: float, lon: float) -> float:
    """Distance in metres from a point to the study-area box (0 if inside)."""
    dy = max(BBOX["min_lat"] - lat, 0.0, lat - BBOX["max_lat"]) * 110574.0
    dx = max(BBOX["min_lon"] - lon, 0.0, lon - BBOX["max_lon"]) * 111320.0 * math.cos(math.radians(lat))
    return math.hypot(dx, dy)
