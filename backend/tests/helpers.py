"""Shared test helpers (standard library unittest only; no extra dependencies)."""

from __future__ import annotations

import dataclasses
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
PROJECT_ROOT = BACKEND.parent
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

ROLE_BY_SLUG = {"weather": "weather_manager", "flood": "flood_manager",
                "traffic": "traffic_manager", "parking": "parking_manager"}


class Clock:
    """Controllable clock for lockout / expiry tests."""

    def __init__(self, start: float = 1_800_000_000.0):
        self.t = start

    def __call__(self) -> float:
        return self.t

    def advance(self, seconds: float) -> None:
        self.t += seconds


def test_settings(db_path, **overrides):
    from app.core.config import get_settings
    return dataclasses.replace(get_settings(), db_path=Path(db_path), auth_enforced=True, **overrides)


class TempDbCase(unittest.TestCase):
    """Each test class gets its own throw-away SQLite database. The project's real
    data/sqlite/parallax.db is never touched by tests."""

    @classmethod
    def setUpClass(cls):
        cls.tmpdir = tempfile.mkdtemp(prefix="pu_test_")
        cls.db_path = Path(cls.tmpdir) / "test.db"
        os.environ["PARALLAX_DB_PATH"] = str(cls.db_path)
        os.environ["PARALLAX_AUTH_ENFORCED"] = "true"
        os.environ["PARALLAX_WEATHER_CACHE_SECONDS"] = "0"
        from app.auth.runtime import reset_auth_service_cache
        reset_auth_service_cache()

    @classmethod
    def tearDownClass(cls):
        from app.auth.runtime import reset_auth_service_cache
        reset_auth_service_cache()
        shutil.rmtree(cls.tmpdir, ignore_errors=True)


def make_managers(service) -> dict:
    """Create the four manager accounts with random passwords; returns slug -> (id, password)."""
    from app.core.security import generate_password
    creds = {}
    for slug, role in ROLE_BY_SLUG.items():
        manager_id = f"{slug.upper()}-T1"
        password = generate_password()
        service.create_manager(manager_id, role, f"{slug.title()} Manager", password)
        creds[slug] = (manager_id, password)
    return creds
