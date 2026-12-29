"""Small geometry helpers on lon/lat data (equirectangular approximation).

Accurate to well under 1% over the ~2 km extent of the study area, which is all this
project needs. Pure Python so it works without shapely.
"""

from __future__ import annotations

import math
from typing import Iterable, Iterator, List, Sequence, Tuple

Coord = Sequence[float]  # [lon, lat, ...]

KY = 110574.0  # metres per degree of latitude near 16.5 degrees N


def _kx(lat: float) -> float:
    return 111320.0 * math.cos(math.radians(lat))


def dist_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    lat_mid = (lat1 + lat2) / 2.0
    return math.hypot((lon2 - lon1) * _kx(lat_mid), (lat2 - lat1) * KY)


def point_segment(lat: float, lon: float, a: Coord, b: Coord) -> Tuple[float, float, float]:
    """Return (distance_m, nearest_lon, nearest_lat) from a point to segment a-b."""
    kx = _kx(lat)
    px, py = lon * kx, lat * KY
    ax, ay = a[0] * kx, a[1] * KY
    bx, by = b[0] * kx, b[1] * KY
    dx, dy = bx - ax, by - ay
    length_sq = dx * dx + dy * dy
    t = 0.0 if length_sq == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / length_sq))
    nx, ny = ax + t * dx, ay + t * dy
    return math.hypot(px - nx, py - ny), a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])


def polyline_length_m(coords: Sequence[Coord]) -> float:
    total = 0.0
    for i in range(len(coords) - 1):
        total += dist_m(coords[i][1], coords[i][0], coords[i + 1][1], coords[i + 1][0])
    return total


def min_distance_to_polyline_m(lat: float, lon: float, coords: Sequence[Coord]) -> float:
    best = float("inf")
    for i in range(len(coords) - 1):
        d, _, _ = point_segment(lat, lon, coords[i], coords[i + 1])
        if d < best:
            best = d
    if best == float("inf") and coords:
        best = dist_m(lat, lon, coords[0][1], coords[0][0])
    return best


def _polygons(geometry: dict) -> List[list]:
    kind = geometry.get("type")
    if kind == "Polygon":
        return [geometry["coordinates"]]
    if kind == "MultiPolygon":
        return list(geometry["coordinates"])
    return []


def point_in_ring(lon: float, lat: float, ring: Sequence[Coord]) -> bool:
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def point_in_geometry(lat: float, lon: float, geometry: dict) -> bool:
    for polygon in _polygons(geometry):
        if point_in_ring(lon, lat, polygon[0]) and not any(point_in_ring(lon, lat, h) for h in polygon[1:]):
            return True
    return False


def polygon_edges(geometry: dict) -> Iterator[Tuple[Coord, Coord]]:
    for polygon in _polygons(geometry):
        for ring in polygon:
            for i in range(len(ring) - 1):
                yield ring[i], ring[i + 1]


def nearest_edge(lat: float, lon: float, geometries: Iterable[dict]) -> Tuple[float, float, float]:
    """Nearest polygon-edge distance over several geometries: (metres, lon, lat)."""
    best = (float("inf"), lon, lat)
    for geometry in geometries:
        for a, b in polygon_edges(geometry):
            d, nlon, nlat = point_segment(lat, lon, a, b)
            if d < best[0]:
                best = (d, nlon, nlat)
    return best
