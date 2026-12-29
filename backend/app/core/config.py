"""Runtime settings for PARALLAX-URBAN.

Values come from environment variables with safe defaults. Nothing secret is stored
here: there are no default passwords and no signing keys (sessions are opaque random
tokens stored hashed in SQLite).
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

# backend/app/core/config.py -> parents[3] is the project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]


def _env_bool(name: str, default: bool) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return default
    try:
        return int(raw)
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    db_path: Path
    auth_enforced: bool
    cookie_name: str
    cookie_secure: bool
    session_idle_minutes: int
    session_absolute_hours: int
    max_failed_attempts: int
    lockout_minutes: int
    login_ip_limit: int          # login attempts allowed per IP ...
    login_ip_window_seconds: int  # ... within this window
    scenario_runs_per_minute: int
    enable_docs: bool


def get_settings() -> Settings:
    """Read settings from the environment (cheap; called per request)."""
    db_env = os.environ.get("PARALLAX_DB_PATH")
    db_path = Path(db_env) if db_env else PROJECT_ROOT / "data" / "sqlite" / "parallax.db"
    return Settings(
        db_path=db_path,
        auth_enforced=_env_bool("PARALLAX_AUTH_ENFORCED", True),
        cookie_name=os.environ.get("PARALLAX_COOKIE_NAME", "pu_session"),
        cookie_secure=_env_bool("PARALLAX_COOKIE_SECURE", False),
        session_idle_minutes=_env_int("PARALLAX_SESSION_IDLE_MINUTES", 30),
        session_absolute_hours=_env_int("PARALLAX_SESSION_ABSOLUTE_HOURS", 8),
        max_failed_attempts=_env_int("PARALLAX_MAX_FAILED_ATTEMPTS", 5),
        lockout_minutes=_env_int("PARALLAX_LOCKOUT_MINUTES", 15),
        login_ip_limit=_env_int("PARALLAX_LOGIN_IP_LIMIT", 20),
        login_ip_window_seconds=_env_int("PARALLAX_LOGIN_IP_WINDOW_SECONDS", 600),
        scenario_runs_per_minute=_env_int("PARALLAX_SCENARIO_RUNS_PER_MINUTE", 30),
        enable_docs=_env_bool("PARALLAX_ENABLE_DOCS", False),
    )
