"""Shared intelligence: cross-module signals and the data-readiness matrix.

Both are computed over ALL modules (weather, flood, traffic, parking, events, GIS) and
then projected per role by `projection.py`. Nothing here is estimated: every cell and
signal comes from a file, a documented record, or a live source that is reported as
unavailable when it cannot be reached.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List

from ..core import study_area
from .scenario_engine import FORECAST_DAYS, IST, Providers

COLUMNS = [
    {"key": "live_feed", "label": "Live feed"},
    {"key": "history", "label": "History"},
    {"key": "spatial_layer", "label": "Spatial layer"},
    {"key": "documented_context", "label": "Documented context"},
    {"key": "prediction_inputs", "label": "Prediction inputs"},
]
MODULE_LABELS = {"weather": "Weather", "flood": "Flood", "traffic": "Traffic", "parking": "Parking",
                 "events": "Events", "gis": "GIS and spatial data"}


def _cell(status: str, detail: str, enable_with: str = "") -> dict:
    return {"status": status, "detail": detail, "enable_with": enable_with}


NA = _cell("not_applicable", "Not applicable to this module.")


def _parse_time(text: Any) -> datetime | None:
    if not isinstance(text, str):
        return None
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=IST)


def build_readiness(providers: Providers) -> dict:
    now = providers.now()
    today = now.astimezone(IST).date()
    series, spatial, events = providers.series(), providers.spatial(), providers.events()

    if series is None:
        history = _cell("unavailable", "No rainfall series file found.", "The daily rainfall CSV for the study area.")
    else:
        info = series.info(today)
        notes = [f"{info['data_from']} to {info['data_through']} ({info['days_present']} days)"]
        for gap in info["gaps"]:
            notes.append(f"gap of {gap['missing_days']} days ({gap['start']} to {gap['end']})")
        notes.append(f"ends {info['days_behind_today']} days before today")
        stale = info["days_behind_today"] > 30 or bool(info["gaps"])
        history = _cell("partial" if stale else "ready", "; ".join(notes) + ".",
                        "Fetch the missing period from the Open-Meteo archive (see scripts/build_extended_rainfall_series.py)." if stale else "")

    area_hazard = spatial.hazard_for_study_area()
    near = [v["nearest_m"] for v in area_hazard.values() if v["nearest_m"] is not None]
    overlap = any(v["overlaps_study_area"] for v in area_hazard.values())
    breach = spatial.breach_points[0] if spatial.breach_points else None
    flood_spatial = (f"APSDMA layers: documented 2024 breach point inside the study area; hazard polygons "
                     + ("overlap it." if overlap else f"do not overlap it (nearest {min(near):g} m)." if near else "not loaded.")
                     if breach else "No breach point layer loaded.")

    named = len(spatial.named_roads())
    road_km = round(spatial.total_length_m / 1000.0, 1)
    inside = [e for e in events if study_area.in_bbox(*(( (e.get("location") or {}).get("latitude") or 0), ((e.get("location") or {}).get("longitude") or 0)))]
    statuses = sorted({e.get("event_status", "unknown") for e in events})
    with_roads = sum(1 for e in events if e.get("affected_roads"))

    rows = {
        "weather": {
            "live_feed": _cell("ready", "Current conditions and a 16-day forecast are fetched live from Open-Meteo on request (reachability is not checked here)."),
            "history": history,
            "spatial_layer": NA,
            "documented_context": _cell("ready", "September 2024 event recorded (window, daily peak, city total)."),
            "prediction_inputs": _cell("partial", "Baseline models only: persistence and moving average. No trained model.", "A validated forecasting model and a current rainfall series."),
        },
        "flood": {
            "live_feed": _cell("unavailable", "No river-level or flood-extent feed. CWC and NRSC data is manual-access only.", "A river gauge feed or georeferenced flood maps."),
            "history": _cell("partial", "Documented September 2024 event and the rainfall series; no gauge history or inundation record.", "Downloaded NRSC/APSAC flood maps and gauge records."),
            "spatial_layer": _cell("partial", flood_spatial, "Georeferenced flood-extent maps for the study area."),
            "documented_context": _cell("partial", "Event record available; NRSC/APSAC maps and the Budameru modelling report are catalogued but not downloaded.", "Download and verify the catalogued source files."),
            "prediction_inputs": _cell("unavailable", "Only a rainfall threshold indicator exists. No flood labels or hydraulic model.", "Flood observations to calibrate against, or a validated hydraulic model."),
        },
        "traffic": {
            "live_feed": _cell("unavailable", "No verified live traffic data (speed, volume, congestion).", "A verified traffic data source for the study area."),
            "history": _cell("unavailable", "No traffic observation history.", "Historical speed or count data."),
            "spatial_layer": _cell("ready", f"{len(spatial.roads)} mapped road lines ({road_km} km); only {named} distinct road names."),
            "documented_context": _cell("partial", f"September 2024 NH-65 closure record; {with_roads} event record(s) name affected roads (text only)."),
            "prediction_inputs": _cell("unavailable", "No traffic data to train or validate any model.", "Verified traffic observations."),
        },
        "parking": {
            "live_feed": _cell("unavailable", "No verified parking occupancy or availability data.", "A verified parking data source."),
            "history": _cell("unavailable", "No parking observation history.", "Historical occupancy records."),
            "spatial_layer": (_cell("unavailable", "0 parking features mapped in OSM for the study area.", "A verified inventory of parking locations with capacity.")
                              if spatial.parking_feature_count() == 0 else
                              _cell("partial", f"{spatial.parking_feature_count()} parking-tagged OSM features; no capacity or occupancy data.", "Verified capacity and occupancy for each location.")),
            "documented_context": _cell("partial", "Dasara event-parking record (40+ designated lots); no lot geometry or capacity."),
            "prediction_inputs": _cell("unavailable", "No parking data to train or validate any model.", "Verified capacity and occupancy data."),
        },
        "events": {
            "live_feed": NA,
            "history": _cell("partial", f"{len(events)} documented record(s); status: {', '.join(statuses) or 'none'}."),
            "spatial_layer": _cell("partial", f"{len(inside)} of {len(events)} record(s) lie inside the study-area boundary."),
            "documented_context": _cell("ready", "Records are sourced from news reports and carry a verification status."),
            "prediction_inputs": NA,
        },
        "gis": {
            "live_feed": NA, "history": NA,
            "spatial_layer": _cell("ready", f"OSM roads, buildings and points for the study area; {len(spatial.roads)} road lines loaded."),
            "documented_context": _cell("ready", "Boundary is an OSM neighbourhood bounding box, not an official administrative boundary."),
            "prediction_inputs": NA,
        },
    }
    return {
        "columns": COLUMNS,
        "rows": [{"module": m, "label": MODULE_LABELS[m], "cells": cells} for m, cells in rows.items()],
        "generated_at": now.isoformat(),
    }


def build_signals(providers: Providers) -> List[dict]:
    now = providers.now()
    today = now.astimezone(IST).date()
    stamp = now.isoformat()
    series, spatial, events = providers.series(), providers.spatial(), providers.events()
    signals: List[dict] = []

    def add(sig_id, domain, title, status, evidence, detail, modules):
        signals.append({"id": sig_id, "domain": domain, "title": title, "status": status, "evidence_type": evidence,
                        "as_of": stamp, "modules": modules, "detail": detail})

    # Live forecast headline (weather), with an honest error state.
    forecast = providers.forecast()
    if forecast and forecast.get("success"):
        daily = (forecast.get("data") or {}).get("daily") or {}
        times, sums = daily.get("time") or [], daily.get("precipitation_sum") or []
        week = [(t, s) for t, s in zip(times[:7], sums[:7]) if s is not None]
        if week:
            top_day, top_mm = max(week, key=lambda p: p[1])
            level = providers.concern(float(top_mm))["concern_level"]
            add("forecast-rain", "weather",
                f"Highest forecast daily rainfall in the next 7 days: {top_mm:g} mm on {top_day} (provisional indicator: {level}).",
                "ok", "live", {"max_daily_mm": top_mm, "date": top_day, "indicator": level,
                               "daily": [{"date": t, "mm": s} for t, s in week],
                               "limitations": ["Model forecast; the indicator uses provisional thresholds and is not an official warning."]},
                ["weather"])
    else:
        add("forecast-rain", "weather", "The live rainfall forecast could not be retrieved.", "error", "live",
            {"reason": (forecast or {}).get("error", "Forecast service unavailable.")}, ["weather"])

    if series is not None:
        info = series.info(today)
        add("series-currency", "weather",
            f"The rainfall series ends {info['data_through']}, {info['days_behind_today']} days before today.",
            "info", "derived", info, ["weather"])

    breach = spatial.breach_points[0] if spatial.breach_points else None
    if breach:
        area = spatial.hazard_for_study_area()
        near = [v["nearest_m"] for v in area.values() if v["nearest_m"] is not None]
        south_m = round((breach["latitude"] - study_area.BBOX["min_lat"]) * 110574.0)
        text = (f"The documented 2024 Budameru breach point lies inside the study area, {south_m} m from its southern edge. "
                + (f"The nearest mapped hazard polygon is {min(near):g} m from the area." if near and not any(v["overlaps_study_area"] for v in area.values())
                   else "A mapped hazard polygon overlaps the study area." if near else ""))
        add("hazard-context", "flood", text.strip(), "info", "derived",
            {"breach": breach, "layers": area, "limitations": ["Proximity facts only; not an inundation map."]}, ["flood", "gis"])

    upcoming = []
    for e in events:
        end = _parse_time(e.get("end_time"))
        if e.get("event_status") != "completed" and (end is None or end >= now):
            upcoming.append(e)
    if upcoming:
        nxt = min(upcoming, key=lambda e: e.get("start_time") or "")
        add("next-event", "events", f"Next documented event: {nxt.get('name')} ({nxt.get('start_time', 'date not recorded')[:10]}).",
            "info", "documented", {"event": nxt}, ["events"])
    else:
        add("next-event", "events", f"No upcoming events in the record ({len(events)} records, all completed).",
            "info", "documented", {"records": len(events)}, ["events"])

    add("traffic-data-gap", "traffic", "No verified live traffic data exists, so congestion cannot be assessed.", "info", "documented",
        {"enable_with": "A verified traffic data source (speed, volume or travel time) for the study area."}, ["traffic"])
    add("parking-data-gap", "parking", "No verified parking locations, capacity or occupancy data exists.", "info", "documented",
        {"enable_with": "A verified parking inventory with capacity and occupancy observations."}, ["parking"])
    return signals
