"""Derived alerts (validated, simple rules only).

Rules implemented:
  RAIN-FORECAST  forecast daily rainfall at or above a provisional indicator threshold
  FORECAST-DOWN  the live forecast could not be retrieved (data notice)
  SERIES-STALE   rainfall series ends more than 30 days ago (data notice)
  SERIES-GAP     rainfall series contains a gap (data notice)
  EVENT-ACTIVE   a documented event is not completed and not yet finished (advisory)
  TRAFFIC-DATA / PARKING-DATA   no verified live data source exists (data notice)

Thresholds are PROVISIONAL (single-event derivation, not validated by a domain expert),
so no severity is assigned and nothing here is an official warning.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import List

from .scenario_engine import IST, PROVISIONAL_NOTE, Providers, FORECAST_DAYS
from .intelligence_service import _parse_time

STALE_AFTER_DAYS = 30


def _base(alert_id, rule_id, kind, domains, title, message, now, **extra) -> dict:
    return {
        "id": alert_id, "rule_id": rule_id, "kind": kind, "domains": domains, "title": title, "message": message,
        "severity": None, "indicator_level": None, "status": "active",
        "location": {"name": "Ajit Singh Nagar, Vijayawada (study area)"},
        "triggered_at": now.isoformat(), "official_warning": False,
        "disclaimer": PROVISIONAL_NOTE if kind == "provisional_indicator" else "Data-quality or advisory notice. Not an official warning.",
        "evidence": {}, "limitations": [], "source": "", **extra,
    }


def evaluate_alerts(providers: Providers) -> List[dict]:
    now = providers.now()
    today = now.astimezone(IST).date()
    series, events = providers.series(), providers.events()
    alerts: List[dict] = []

    forecast = providers.forecast()
    if forecast and forecast.get("success"):
        daily = (forecast.get("data") or {}).get("daily") or {}
        for day, mm in zip(daily.get("time") or [], daily.get("precipitation_sum") or []):
            if mm is None:
                continue
            concern = providers.concern(float(mm))
            level = concern["concern_level"]
            if level == "NONE":
                continue
            a = _base(f"rain-{day}-{level.lower()}", "RAIN-FORECAST", "provisional_indicator", ["weather", "flood"],
                      f"Forecast rainfall reaches the provisional {level} indicator on {day}",
                      f"Forecast daily precipitation is {mm:g} mm, at or above the provisional {level} threshold "
                      f"({concern['thresholds'][level]:g} mm/day).", now)
            a.update({"indicator_level": level, "source": "Open-Meteo forecast (live) and the provisional rainfall indicator thresholds",
                      "evidence": {"forecast_mm": mm, "date": day, "threshold_mm": concern["thresholds"][level], "level": level},
                      "limitations": ["Forecast values are model output.", PROVISIONAL_NOTE, "A rainfall indicator is not a flood prediction."]})
            alerts.append(a)
    else:
        reason = (forecast or {}).get("error", "Forecast service unavailable.")
        a = _base(f"forecast-unavailable-{today.isoformat()}", "FORECAST-DOWN", "data_notice", ["weather", "flood"],
                  "Live rainfall forecast unavailable", f"The forecast could not be retrieved ({reason}). Rainfall alerts cannot be evaluated.", now)
        a.update({"source": "Open-Meteo forecast", "evidence": {"error": reason}})
        alerts.append(a)

    if series is not None:
        behind = (today - series.data_through).days
        if behind > STALE_AFTER_DAYS:
            a = _base(f"series-stale-{series.data_through.isoformat()}", "SERIES-STALE", "data_notice", ["weather"],
                      "Rainfall series is out of date", f"The rainfall series ends {series.data_through.isoformat()}, {behind} days before today.", now)
            a.update({"source": series.source_file, "evidence": {"data_through": series.data_through.isoformat(), "days_behind": behind}})
            alerts.append(a)
        for start, end, n in series.gaps():
            a = _base(f"series-gap-{start.isoformat()}", "SERIES-GAP", "data_notice", ["weather"],
                      "Rainfall series has a gap", f"{n} days are missing ({start.isoformat()} to {end.isoformat()}); they are not filled in.", now)
            a.update({"source": series.source_file, "evidence": {"gap_start": start.isoformat(), "gap_end": end.isoformat(), "missing_days": n}})
            alerts.append(a)

    for e in events:
        end = _parse_time(e.get("end_time"))
        if e.get("event_status") != "completed" and (end is None or end >= now):
            a = _base(f"event-{e.get('id')}-{e.get('event_status')}", "EVENT-ACTIVE", "event_advisory", ["traffic", "parking"],
                      f"Documented event: {e.get('name')}", f"Event status is '{e.get('event_status')}'. Affected roads recorded: "
                      f"{', '.join(e.get('affected_roads') or []) or 'none recorded'}.", now)
            a.update({"source": f"Event record {e.get('id')}", "evidence": {"start_time": e.get("start_time"), "end_time": e.get("end_time"),
                                                                              "verification_status": e.get("verification_status")}})
            alerts.append(a)

    for domain, rule, title, msg in (
        ("traffic", "TRAFFIC-DATA", "No verified live traffic data", "Congestion cannot be assessed or alerted on until a verified traffic source exists."),
        ("parking", "PARKING-DATA", "No verified live parking data", "Occupancy cannot be assessed or alerted on until a verified parking source exists."),
    ):
        a = _base(f"{rule.lower()}", rule, "data_notice", [domain], title, msg, now)
        a.update({"source": "Project data inventory", "evidence": {"live_sources_configured": 0}})
        alerts.append(a)
    return alerts
