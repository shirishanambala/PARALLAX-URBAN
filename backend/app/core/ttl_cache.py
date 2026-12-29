"""Tiny in-memory TTL cache decorator (used so dashboards that poll do not hammer
Open-Meteo or write a raw snapshot file on every request).

Only results whose dict has "success": True are cached, so a failed call is retried on
the next request. Set PARALLAX_WEATHER_CACHE_SECONDS=0 to disable caching.
"""

from __future__ import annotations

import functools
import os
import threading
import time
from typing import Any, Callable


def ttl_cache(default_seconds: int, env_var: str = "PARALLAX_WEATHER_CACHE_SECONDS") -> Callable:
    def decorator(func: Callable) -> Callable:
        store: dict = {}
        lock = threading.Lock()

        @functools.wraps(func)
        def wrapper(self, *args: Any, **kwargs: Any):
            raw = os.environ.get(env_var)
            seconds = default_seconds
            if raw is not None and raw.strip().lstrip("-").isdigit():
                seconds = int(raw)
            if seconds <= 0:
                return func(self, *args, **kwargs)
            key = (func.__name__, args, tuple(sorted(kwargs.items())))
            now = time.monotonic()
            with lock:
                hit = store.get(key)
                if hit and now - hit[0] < seconds:
                    return hit[1]
            result = func(self, *args, **kwargs)
            if isinstance(result, dict) and result.get("success") is True:
                with lock:
                    store[key] = (time.monotonic(), result)
            return result

        wrapper.cache_clear = lambda: store.clear()  # type: ignore[attr-defined]
        return wrapper

    return decorator
