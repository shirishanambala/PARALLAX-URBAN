"""Stub providers for engine tests. Synthetic series/events here are TEST FIXTURES only;
the application never generates data."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

import helpers  # noqa: F401
from app.services.rainfall_series import RainfallSeries
from app.services.scenario_engine import Providers
from app.services.spatial_facts import get_spatial_facts

THRESHOLDS = {"LOW": 50.0, "MEDIUM": 100.0, "HIGH": 200.0}
NOW = datetime(2026, 12, 15, 6, 30, tzinfo=timezone.utc)


def stub_concern(mm: float) -> dict:
    level = "HIGH" if mm >= 200 else "MEDIUM" if mm >= 100 else "LOW" if mm >= 50 else "NONE"
    return {"concern_level": level, "thresholds": THRESHOLDS}


def make_series(start=date(2022, 1, 1), end=date(2024, 12, 31), skip=(), peak=None) -> RainfallSeries:
    values, d = {}, start
    while d <= end:
        if not any(a <= d <= b for a, b in skip):
            values[d] = 0.0
        d += timedelta(days=1)
    values[date(2024, 8, 31)] = 175.2 if date(2024, 8, 31) in values else 0.0
    for d, mm in (peak or {}).items():
        values[d] = mm
    return RainfallSeries(values, "test_series.csv")


def forecast_ok(day: str, mm: float) -> dict:
    d0 = date.fromisoformat(day)
    times = [(d0 + timedelta(days=i)).isoformat() for i in range(16)]
    sums = [mm if i == 0 else 1.0 for i in range(16)]
    return {"success": True, "data": {"daily": {"time": times, "precipitation_sum": sums}}}


FORECAST_DOWN = {"success": False, "error": "Network unreachable (test)"}

EVENT_INSIDE = {"id": "ev-inside", "name": "Test Utsav", "event_type": "festival", "event_status": "completed",
                "location": {"name": "MBP Stadium", "latitude": 16.539, "longitude": 80.645},
                "start_time": "2026-11-21T00:00:00", "end_time": "2026-11-23T23:59:59",
                "affected_roads": ["Test Road"], "verification_status": "verified", "expected_attendance": "Large"}
EVENT_OUTSIDE = {"id": "ev-outside", "name": "Test Dasara", "event_type": "festival", "event_status": "completed",
                 "location": {"name": "Indrakeeladri", "latitude": 16.525, "longitude": 80.640},
                 "start_time": "2026-10-11T00:00:00", "end_time": "2026-10-20T23:59:59",
                 "affected_roads": [], "verification_status": "verified", "expected_attendance": "Large"}
EVENT_ACTIVE = {"id": "ev-active", "name": "Upcoming Fair", "event_type": "public_event", "event_status": "planned",
                "location": {"name": "Somewhere", "latitude": 16.54, "longitude": 80.64},
                "start_time": "2026-12-20T00:00:00", "end_time": "2026-12-22T23:59:59",
                "affected_roads": ["Ring Road"], "verification_status": "unverified", "expected_attendance": "Medium"}


def providers(series="default", events=None, forecast=None, now=NOW) -> Providers:
    ser = make_series() if series == "default" else series
    return Providers(
        series=lambda: ser, spatial=get_spatial_facts,
        events=lambda: list(events if events is not None else [EVENT_INSIDE, EVENT_OUTSIDE]),
        concern=stub_concern, forecast=lambda: forecast if forecast is not None else FORECAST_DOWN,
        now=lambda: now,
    )
