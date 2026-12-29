"""Wires the scenario engine and intelligence services to the project's real services.

Imports are lazy so that unit tests can inject stubs without needing pandas/httpx, and so
the existing `EventService` instance (which holds the live in-memory event list) is
reused instead of creating a second copy that could go stale.
"""

from __future__ import annotations

import concurrent.futures
import functools
from typing import List

from .rainfall_series import load_rainfall_series
from .scenario_engine import FORECAST_DAYS, Providers
from .spatial_facts import get_spatial_facts

FORECAST_TIMEOUT_SECONDS = 8
_executor = concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="pu-forecast")


@functools.lru_cache(maxsize=1)
def _prediction_service():
    from .prediction_service import PredictionService
    return PredictionService()


@functools.lru_cache(maxsize=1)
def _weather_service():
    from .weather_service import WeatherService
    return WeatherService()


def _events() -> List[dict]:
    from ..routes.events import event_service  # the existing instance, not a copy
    return list(event_service.get_events().get("events", []))


def _concern(mm: float) -> dict:
    return _prediction_service().get_flood_concern_indicator(mm)


def _forecast() -> dict:
    """Live forecast with a hard timeout. Failures are returned, never raised."""
    try:
        future = _executor.submit(_weather_service().get_forecast, FORECAST_DAYS)
        return future.result(timeout=FORECAST_TIMEOUT_SECONDS)
    except concurrent.futures.TimeoutError:
        return {"success": False, "error": f"Forecast request timed out after {FORECAST_TIMEOUT_SECONDS} seconds."}
    except Exception as exc:  # pragma: no cover - defensive
        return {"success": False, "error": f"{type(exc).__name__}: {exc}"}


def build_providers() -> Providers:
    return Providers(series=load_rainfall_series, spatial=get_spatial_facts, events=_events,
                     concern=_concern, forecast=_forecast)
