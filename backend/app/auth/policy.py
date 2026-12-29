"""Role-based access policy: one reviewable table that maps request paths to roles.

Default is DENY: any path without a matching rule is refused. The middleware applies
this table to every request, so the seven existing route modules did not need to change.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from ..core.database import ROLES

PUBLIC = "public"
ANY = "any_authenticated"
ROLE_LIST = "roles"

SLUG_TO_ROLE = {
    "weather": "weather_manager",
    "flood": "flood_manager",
    "traffic": "traffic_manager",
    "parking": "parking_manager",
}
ROLE_TO_SLUG = {role: slug for slug, role in SLUG_TO_ROLE.items()}

SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})


@dataclass(frozen=True)
class Rule:
    access: str                      # PUBLIC | ANY | ROLE_LIST
    roles: frozenset = frozenset()   # used when access == ROLE_LIST


def _roles(*names: str) -> Rule:
    return Rule(ROLE_LIST, frozenset(names))


_PUBLIC = Rule(PUBLIC)
_ANY = Rule(ANY)

# (path prefix, rule). Order matters only for the special-cased entries below.
DOMAIN_RULES = [
    ("/api/weather", _roles("weather_manager")),
    ("/api/flood", _roles("flood_manager")),
    ("/api/traffic", _roles("traffic_manager")),
    ("/api/parking", _roles("parking_manager")),
    # Rainfall baselines and the rainfall concern indicator serve Weather and Flood.
    ("/api/prediction", _roles("weather_manager", "flood_manager")),
    # Shared reference data every signed-in manager may read.
    ("/api/osm", _ANY),
    # Shared intelligence: handlers project each response to the caller's own role.
    ("/api/scenario", _ANY),
    ("/api/intelligence", _ANY),
    ("/api/alerts", _ANY),
]


def normalize_path(path: str) -> Optional[str]:
    """Return a canonical path, or None if it looks like a traversal attempt."""
    if "//" in path or "\\" in path:
        return None
    parts = path.split("/")
    if any(p in ("..", ".") for p in parts):
        return None
    if len(path) > 1 and path.endswith("/"):
        path = path.rstrip("/")
    return path


def _matches(path: str, prefix: str) -> bool:
    return path == prefix or path.startswith(prefix + "/")


def authorize(method: str, path: str, enable_docs: bool = False) -> Optional[Rule]:
    """Return the Rule for this request, or None when no rule exists (deny)."""
    method = method.upper()
    clean = normalize_path(path)
    if clean is None:
        return None

    if clean in ("/", "/health") and method in ("GET", "HEAD"):
        return _PUBLIC
    if enable_docs and clean in ("/docs", "/redoc", "/openapi.json", "/docs/oauth2-redirect"):
        return _PUBLIC

    if clean == "/api/auth/login":
        return _PUBLIC if method == "POST" else None
    if clean == "/api/auth/logout":
        return _ANY if method == "POST" else None
    if clean == "/api/auth/me":
        return _ANY if method == "GET" else None

    # Events: every manager may read; only the Traffic Manager may create/edit/delete.
    if _matches(clean, "/api/events"):
        return _ANY if method in SAFE_METHODS else _roles("traffic_manager")

    for prefix, rule in DOMAIN_RULES:
        if _matches(clean, prefix):
            return rule
    return None


def role_allowed(rule: Rule, role: str) -> bool:
    if rule.access in (PUBLIC, ANY):
        return True
    return role in rule.roles


assert set(ROLE_TO_SLUG) == set(ROLES)
