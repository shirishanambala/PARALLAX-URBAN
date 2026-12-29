"""Process-wide AuthService instance (created lazily, one per database path)."""

from __future__ import annotations

import threading
from typing import Dict, Tuple

from ..core.config import Settings, get_settings
from .service import AuthService

_lock = threading.Lock()
_instances: Dict[Tuple[str, int, int, int, int], AuthService] = {}


def get_auth_service(settings: Settings | None = None) -> AuthService:
    settings = settings or get_settings()
    key = (str(settings.db_path), settings.session_idle_minutes, settings.session_absolute_hours,
           settings.max_failed_attempts, settings.lockout_minutes)
    with _lock:
        service = _instances.get(key)
        if service is None:
            service = AuthService(settings.db_path, settings)
            _instances[key] = service
        return service


def reset_auth_service_cache() -> None:
    """Forget cached instances (used by tests that switch databases)."""
    with _lock:
        _instances.clear()
