"""PARALLAX-URBAN what-if Scenario Engine (rule-based, modular, no trained model).

Pipeline:  validate input -> gather evidence through injected providers -> evaluate rules
-> grade every result (status + evidence type + limitations) -> assemble a FULL
assessment. Role projection (what each manager may see) happens afterwards in
`projection.py`, so the engine itself never needs to know who is asking.

What this engine is NOT: it is not a trained model and does not simulate traffic,
flooding or parking behaviour. Every output is a threshold rule, arithmetic on real
data, a documented record, or an explicit "not estimable". Replace or extend a domain
builder (`_weather`, `_flood`, `_traffic`, `_parking`) to plug in a validated model later.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from typing import Any, Callable, Dict, List, Optional

from ..core import geo, study_area
from . import documented_facts as facts
from .rainfall_series import RainfallSeries
from .spatial_facts import HAZARD_LAYERS, SpatialFacts

DOMAINS = ("weather", "flood", "traffic", "parking")
EVENT_TYPES = ("festival", "public_event", "religious", "emergency", "road_closure")
RAINFALL_MAX_MM = 400.0
FORECAST_DAYS = 16
EXPLANATION_LABEL = "Rule-Based – No LLM"
IST = timezone(timedelta(hours=5, minutes=30))

UNSUPPORTED_INPUTS = {
    "expected_attendance": "Event size is not modelled: there is no attendance-to-impact data or validated model.",
    "event_size": "Event size is not modelled: there is no attendance-to-impact data or validated model.",
    "parking_capacity_change_pct": "Cannot be evaluated: no verified parking capacity baseline exists.",
    "parking_capacity": "Cannot be evaluated: no verified parking capacity baseline exists.",
}

PROVISIONAL_NOTE = ("Thresholds are provisional (derived from a single event) and have not been validated "
                    "by a domain expert. This is not an official warning.")


class ValidationError(Exception):
    def __init__(self, errors: List[dict]):
        super().__init__("; ".join(e["message"] for e in errors))
        self.errors = errors


@dataclass
class Providers:
    """Everything the engine reads. Tests inject stubs; the app injects real services."""
    series: Callable[[], Optional[RainfallSeries]]
    spatial: Callable[[], SpatialFacts]
    events: Callable[[], List[dict]]
    concern: Callable[[float], dict]               # rule-based indicator (PredictionService)
    forecast: Callable[[], dict]                   # WeatherService.get_forecast(days=16) result
    now: Callable[[], datetime] = lambda: datetime.now(timezone.utc)


# --------------------------------------------------------------------- helpers
def _clip(text: str, limit: int = 160) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _dim(dim_id: str, domain: str, question: str, status: str, evidence_type: Optional[str], summary: str,
         *, basis: str = "", data_window: str = "", limitations: Optional[List[str]] = None,
         sources: Optional[List[str]] = None, values: Optional[dict] = None,
         reason: str = "", enable_with: str = "") -> dict:
    return {
        "id": dim_id, "domain": domain, "question": question, "status": status,
        "evidence_type": evidence_type, "summary": summary, "values": values or {},
        "basis": basis, "data_window": data_window, "limitations": limitations or [],
        "sources": sources or [], "reason": reason, "enable_with": enable_with,
    }


def _not_estimable(dim_id: str, domain: str, question: str, reason: str, enable_with: str) -> dict:
    return _dim(dim_id, domain, question, "not_estimable", None, "Not estimable.", reason=reason, enable_with=enable_with)


def _not_applicable(dim_id: str, domain: str, question: str, reason: str) -> dict:
    return _dim(dim_id, domain, question, "not_applicable", None, "Not applicable to this scenario.", reason=reason)


def _coverage(dims: List[dict]) -> dict:
    counts = {"answered": 0, "analogue_only": 0, "not_estimable": 0, "not_applicable": 0, "error": 0}
    for d in dims:
        counts[d["status"]] = counts.get(d["status"], 0) + 1
    return counts


# ------------------------------------------------------------------ validation
def validate_input(payload: Any, providers: Providers) -> dict:
    if not isinstance(payload, dict):
        raise ValidationError([{"field": "body", "message": "Request body must be a JSON object."}])
    errors: List[dict] = []
    ignored: List[dict] = []
    known = {"rainfall_mm_per_day", "date", "event", "closed_roads"}
    for key in payload:
        if key not in known:
            ignored.append({"field": key, "reason": UNSUPPORTED_INPUTS.get(key, "Not a supported scenario parameter; ignored.")})

    rain = payload.get("rainfall_mm_per_day")
    if isinstance(rain, bool) or not isinstance(rain, (int, float)) or not math.isfinite(rain):
        errors.append({"field": "rainfall_mm_per_day", "message": "Rainfall must be a number of millimetres per day."})
        rain = None
    elif not (0 < rain <= RAINFALL_MAX_MM):
        errors.append({"field": "rainfall_mm_per_day", "message": f"Rainfall must be greater than 0 and at most {RAINFALL_MAX_MM:g} mm per day."})

    today = providers.now().astimezone(IST).date()
    scenario_date = today
    raw_date = payload.get("date")
    if raw_date not in (None, ""):
        try:
            scenario_date = date.fromisoformat(str(raw_date)[:10])
            if not (date(2000, 1, 1) <= scenario_date <= date(2100, 12, 31)):
                raise ValueError
        except ValueError:
            errors.append({"field": "date", "message": "Date must be a valid ISO date (YYYY-MM-DD) between 2000 and 2100."})

    event = None
    raw_event = payload.get("event")
    if raw_event is not None:
        event = _normalize_event(raw_event, providers, errors)

    closed: List[str] = []
    raw_closed = payload.get("closed_roads", [])
    if raw_closed in (None, ""):
        raw_closed = []
    if not isinstance(raw_closed, list) or len(raw_closed) > 10 or any(
            not isinstance(n, str) or not n.strip() or len(n) > 80 for n in raw_closed):
        errors.append({"field": "closed_roads", "message": "closed_roads must be a list of up to 10 road names."})
    else:
        closed = [n.strip() for n in raw_closed]

    if errors:
        raise ValidationError(errors)
    return {"rainfall_mm_per_day": float(rain), "date": scenario_date, "event": event,
            "closed_roads": closed, "ignored_inputs": ignored, "today": today}


def _normalize_event(raw: Any, providers: Providers, errors: List[dict]) -> Optional[dict]:
    if not isinstance(raw, dict):
        errors.append({"field": "event", "message": "event must be an object."})
        return None
    mode = raw.get("mode")
    if mode == "documented":
        event_id = raw.get("event_id")
        record = next((e for e in providers.events() if e.get("id") == event_id), None) if isinstance(event_id, str) else None
        if record is None:
            errors.append({"field": "event.event_id", "message": "No documented event with this id."})
            return None
        loc = record.get("location") or {}
        lat, lon = loc.get("latitude"), loc.get("longitude")
        return {
            "mode": "documented", "event_id": record["id"], "name": record.get("name"),
            "event_type": record.get("event_type"), "latitude": lat, "longitude": lon,
            "location_name": loc.get("name"),
            "inside_study_area": study_area.in_bbox(lat, lon) if lat is not None else False,
            "distance_outside_m": round(study_area.distance_to_bbox_m(lat, lon), 0) if lat is not None else None,
            "event_status": record.get("event_status"), "verification_status": record.get("verification_status"),
            "start_time": record.get("start_time"), "end_time": record.get("end_time"),
            "affected_roads": list(record.get("affected_roads") or []),
            "attendance_text": record.get("expected_attendance"),
        }
    if mode == "hypothetical":
        etype, lat, lon = raw.get("event_type"), raw.get("latitude"), raw.get("longitude")
        name = raw.get("name") if isinstance(raw.get("name"), str) else None
        bad = False
        if etype not in EVENT_TYPES:
            errors.append({"field": "event.event_type", "message": f"event_type must be one of: {', '.join(EVENT_TYPES)}."})
            bad = True
        for key, val in (("latitude", lat), ("longitude", lon)):
            if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
                errors.append({"field": f"event.{key}", "message": f"{key} must be a number."})
                bad = True
        if bad:
            return None
        if not study_area.in_bbox(lat, lon):
            errors.append({"field": "event.location", "message": "Outside the Ajit Singh Nagar study area. Hypothetical events must be placed inside it."})
            return None
        return {
            "mode": "hypothetical", "event_id": None, "name": (name or "Hypothetical event")[:80],
            "event_type": etype, "latitude": float(lat), "longitude": float(lon), "location_name": None,
            "inside_study_area": True, "distance_outside_m": 0.0, "event_status": "hypothetical",
            "verification_status": "hypothetical", "start_time": None, "end_time": None,
            "affected_roads": [], "attendance_text": None,
        }
    errors.append({"field": "event.mode", "message": "event.mode must be 'documented' or 'hypothetical'."})
    return None


# ------------------------------------------------------------------- the engine
def assess(inp: dict, providers: Providers) -> dict:
    now = providers.now()
    series = providers.series()
    spatial = providers.spatial()
    rain = inp["rainfall_mm_per_day"]
    concern = providers.concern(rain)
    ctx = {"inp": inp, "series": series, "spatial": spatial, "concern": concern, "now": now, "providers": providers}

    warnings: List[str] = []
    if series is None:
        warnings.append("No rainfall series file was found; history-based questions are not estimable.")
    else:
        behind = (inp["today"] - series.data_through).days
        if behind > 30:
            warnings.append(f"The rainfall series ends {series.data_through.isoformat()} ({behind} days before today); "
                            "history-based answers describe the past, not current conditions.")
        for start, end, n in series.gaps():
            warnings.append(f"The rainfall series has a gap of {n} days ({start.isoformat()} to {end.isoformat()}); gap days are not filled in.")
    event = inp["event"]
    if event and not event["inside_study_area"]:
        warnings.append(f"The selected event lies {int(event['distance_outside_m'])} m outside the study-area boundary. "
                        "It is used as context only; roads and hazard proximity are not computed for locations outside the study area.")
    for item in inp["ignored_inputs"]:
        warnings.append(f"Input '{item['field']}' was not used. {item['reason']}")
    warnings.append(PROVISIONAL_NOTE)

    builders = {"weather": _weather, "flood": _flood, "traffic": _traffic, "parking": _parking}
    domains: Dict[str, dict] = {}
    for name in DOMAINS:
        try:
            dims = builders[name](ctx)
        except Exception as exc:  # one failing domain must not break the others
            dims = [_dim(f"{name}.engine_error", name, "Assessment", "error", None, "This assessment failed.",
                         reason=f"{type(exc).__name__}: {exc}")]
        domains[name] = {"domain": name, "headline": _headline(name, dims, ctx), "coverage": _coverage(dims), "dimensions": dims}

    if inp["closed_roads"]:
        closure = ctx.get("closure")
        if closure and closure["unmatched"]:
            warnings.append("No mapped road named: " + ", ".join(closure["unmatched"]) +
                            f". Only {len(ctx['spatial'].named_roads())} distinct road names exist in the OSM data.")

    return {
        "scenario": {
            "rainfall_mm_per_day": rain, "date": inp["date"].isoformat(), "event": event,
            "closed_roads": inp["closed_roads"], "ignored_inputs": inp["ignored_inputs"],
        },
        "generated_at": now.isoformat(),
        "data_through": series.data_through.isoformat() if series else None,
        "labels": {"explanation": EXPLANATION_LABEL,
                   "engine": "Rule-based scenario assessment. Thresholds, arithmetic and documented records only; no trained model."},
        "warnings": warnings,
        "baseline": _baseline(ctx),
        "comparison": _comparison(ctx, domains),
        "domains": domains,
        "spatial": _spatial(ctx),
        "explanation": _explanation(inp, domains, ctx),
        "indicators": _indicators(ctx),
    }


# ---------------------------------------------------------------------- weather
def _weather(ctx: dict) -> List[dict]:
    inp, series, concern = ctx["inp"], ctx["series"], ctx["concern"]
    rain = inp["rainfall_mm_per_day"]
    thr = concern.get("thresholds", {})
    level = concern["concern_level"]
    dims: List[dict] = []

    q = "How does this rainfall compare with the provisional rainfall indicator rules?"
    if level == "NONE":
        summary = f"{rain:g} mm/day is below the lowest provisional indicator threshold ({thr.get('LOW', 50):g} mm/day)."
    else:
        summary = f"{rain:g} mm/day reaches the provisional {level} indicator (threshold {thr.get(level):g} mm/day)."
    dims.append(_dim("weather.rainfall_indicator", "weather", q, "answered", "rule_based", summary,
                     basis="Threshold rule from the existing rainfall concern indicator (50 / 100 / 200 mm per day).",
                     limitations=[PROVISIONAL_NOTE, "A rainfall indicator is not a flood prediction."],
                     sources=["PredictionService.get_flood_concern_indicator"], values={"level": level, "thresholds": thr}))

    q = "How often has rainfall this large occurred in the available series?"
    if series is None:
        dims.append(_not_estimable("weather.history_frequency", "weather", q, "No rainfall series is available.",
                                   "A daily rainfall series for the study area."))
    else:
        n, total = series.count_at_least(rain), len(series)
        peak_date, peak = series.maximum()
        window = f"{series.data_from.isoformat()} to {series.data_through.isoformat()} ({total} days present)"
        if rain > peak:
            summary = f"No day in the series reached {rain:g} mm; the maximum was {peak:g} mm on {peak_date.isoformat()}."
        else:
            summary = f"{n} of {total} days in the series reached {rain:g} mm or more (maximum {peak:g} mm on {peak_date.isoformat()})."
        limits = ["Reanalysis data (ERA5-Land via Open-Meteo), not ground gauge measurements.",
                  "A short series says little about long-return-period rainfall."]
        for a, b, gap in series.gaps():
            limits.append(f"Gap of {gap} days ({a.isoformat()} to {b.isoformat()}) is not filled in.")
        dims.append(_dim("weather.history_frequency", "weather", q, "answered", "derived", summary,
                         basis="Count of days with precipitation_sum_mm at or above the scenario rainfall.",
                         data_window=window, limitations=limits, sources=[series.source_file],
                         values={"days_at_or_above": n, "days_in_series": total, "series_max_mm": peak,
                                 "series_max_date": peak_date.isoformat()}))

    q = "How does this rainfall compare with the documented September 2024 event?"
    sept = facts.SEPT_2024
    peak = sept["peak_daily_rainfall"]
    values = {"documented_peak_daily_mm": peak["value_mm"], "documented_peak_date": peak["date"],
              "documented_city_event_total_mm": sept["city_event_total"]["value_mm"]}
    text = (f"Documented daily peak: {peak['value_mm']:g} mm at {peak['where']} on {peak['date']}. "
            f"Scenario rainfall is {rain:g} mm/day.")
    limits = ["The 334.2 mm Vijayawada figure is an event-period figure, not a daily value, so it is not used as a daily comparison.",
              "Documented gauge figures come from reports recorded in the project and were not re-verified here."]
    if series is not None:
        window_sum, present, expected = series.sum_between(date(2024, 8, 27), date(2024, 9, 4))
        if present:
            values["series_total_in_event_window_mm"] = window_sum
            values["series_days_present_in_window"] = present
            text += (f" The series total for {sept['event_window']['start']} to {sept['event_window']['end']} is "
                     f"{window_sum:g} mm ({present} of {expected} days present).")
    dims.append(_dim("weather.sept2024_comparison", "weather", q, "analogue_only", "documented", text,
                     basis="Documented project record compared with the scenario input; no extrapolation.",
                     data_window="2024-08-27 to 2024-09-04", limitations=limits, sources=sept["sources"], values=values))

    q = "What does the weather forecast say for the scenario date?"
    offset = (inp["date"] - inp["today"]).days
    if not (0 <= offset < FORECAST_DAYS):
        dims.append(_not_applicable("weather.forecast_context", "weather", q,
                                    f"The live forecast covers today and the next {FORECAST_DAYS - 1} days only."))
    else:
        result = ctx["providers"].forecast()
        if not result or not result.get("success"):
            dims.append(_dim("weather.forecast_context", "weather", q, "error", None, "The live forecast could not be retrieved.",
                             reason=(result or {}).get("error", "Forecast service unavailable."), sources=["Open-Meteo forecast"]))
        else:
            daily = (result.get("data") or {}).get("daily") or {}
            times, sums = daily.get("time") or [], daily.get("precipitation_sum") or []
            key = inp["date"].isoformat()
            if key in times and times.index(key) < len(sums) and sums[times.index(key)] is not None:
                mm = float(sums[times.index(key)])
                dims.append(_dim("weather.forecast_context", "weather", q, "answered", "live",
                                 f"Forecast daily precipitation for {key}: {mm:g} mm (scenario assumes {rain:g} mm).",
                                 basis="Open-Meteo forecast daily precipitation_sum.", data_window=key,
                                 limitations=["Model forecast; accuracy beyond a few days is limited."],
                                 sources=["Open-Meteo forecast"], values={"forecast_mm": mm}))
            else:
                dims.append(_dim("weather.forecast_context", "weather", q, "error", None, "The forecast has no value for this date.",
                                 reason="Date missing from the forecast response.", sources=["Open-Meteo forecast"]))

    dims.append(_not_estimable("weather.intraday_timing", "weather", "When during the day would the rain fall?",
                               "Rainfall is handled as a daily total; hourly timing is not modelled.",
                               "A validated hourly rainfall model or observed hourly records for the event."))
    return dims


# ------------------------------------------------------------------------ flood
def _flood(ctx: dict) -> List[dict]:
    inp, spatial, concern = ctx["inp"], ctx["spatial"], ctx["concern"]
    rain, event = inp["rainfall_mm_per_day"], inp["event"]
    level = concern["concern_level"]
    dims: List[dict] = []

    dims.append(_dim("flood.concern_level", "flood", "What provisional rainfall concern level does this rainfall give?",
                     "answered", "rule_based", f"Provisional rainfall concern level: {level}. This is a rainfall indicator, not a flood prediction.",
                     basis="Existing rainfall concern indicator thresholds.", limitations=[PROVISIONAL_NOTE,
                     "Does not account for drainage, river levels, soil moisture or upstream releases."],
                     sources=["PredictionService.get_flood_concern_indicator"], values={"level": level}))

    peak = facts.SEPT_2024["peak_daily_rainfall"]
    dims.append(_dim("flood.sept2024_analogue", "flood", "What happened in the documented September 2024 event?", "analogue_only", "documented",
                     f"Documented: Budameru breach and about {facts.SEPT_2024['nh65_closure_hours']} hours of NH-65 closure, with a daily peak of "
                     f"{peak['value_mm']:g} mm at {peak['where']} on {peak['date']}. Scenario rainfall is {rain:g} mm/day.",
                     basis="Documented record shown as an analogue; the scenario is not extrapolated from it.",
                     data_window="2024-08-27 to 2024-09-04",
                     limitations=["Street-level flood depth, duration and affected buildings are not available for this event."],
                     sources=facts.SEPT_2024["sources"]))

    q = "How far are mapped flood hazards and the documented 2024 breach point from the event location?"
    area_hazard = spatial.hazard_for_study_area()
    nearest_area = [v["nearest_m"] for v in area_hazard.values() if v["nearest_m"] is not None]
    limits = ["The mapped layers describe Krishna river and reservoir hazards from APSDMA; they do not map local drainage or rainfall flooding, "
              "so the absence of a mapped zone does not mean the area is safe.",
              "Distances are straight-line and measured to the study-area box or the event point."]
    if event is None or not event["inside_study_area"]:
        why = ("No event location was chosen; showing study-area facts." if event is None
               else "The event lies outside the study area; showing study-area facts.")
        overlap = any(v["overlaps_study_area"] for v in area_hazard.values())
        d = min(nearest_area) if nearest_area else None
        summary = (why + (" A mapped hazard polygon overlaps the study area." if overlap else
                          (f" No mapped hazard polygon overlaps the study area; the nearest is {d:g} m away." if d is not None else "")))
        breach = spatial.breach_points[0] if spatial.breach_points else None
        if breach:
            summary += f" The documented 2024 breach point ({breach['label']}) lies inside the study area."
        dims.append(_dim("flood.hazard_proximity", "flood", q, "answered", "derived", summary,
                         basis="Exact edge-to-box distance between APSDMA polygons and the study-area bounding box.",
                         limitations=limits, sources=["APSDMA layers (filtered)", "Study-area bounding box"],
                         values={"layers": area_hazard, "event_location": None}))
    else:
        lat, lon = event["latitude"], event["longitude"]
        hz = spatial.hazard_for_point(lat, lon)
        breach = spatial.breach_for_point(lat, lon)
        inside = [HAZARD_LAYERS[k] for k, v in hz.items() if v["inside"]]
        near = [v["nearest_m"] for v in hz.values() if v["nearest_m"] is not None]
        parts = []
        if inside:
            parts.append("The event location is inside: " + ", ".join(inside) + ".")
        elif near:
            parts.append(f"The event location is not inside any mapped hazard polygon; the nearest is {min(near):g} m away.")
        if breach:
            parts.append(f"It is {breach['distance_m']:g} m from the documented 2024 breach point ({breach['label']}).")
        dims.append(_dim("flood.hazard_proximity", "flood", q, "answered", "derived", " ".join(parts) or "No hazard layers are loaded.",
                         basis="Point-in-polygon and nearest-edge distance on the APSDMA layers; distance to the breach point.",
                         limitations=limits, sources=["APSDMA layers (filtered)", "Event location"],
                         values={"layers": hz, "breach": breach, "event_location": {"latitude": lat, "longitude": lon}}))

    dims.append(_not_estimable("flood.depth_extent", "flood", "How deep and how widespread would flooding be, and when?",
                               "No gauge feed, no georeferenced flood-extent map and no hydraulic model exist for the study area.",
                               "A georeferenced inundation map, river-level observations or a validated hydraulic model."))
    return dims


# ---------------------------------------------------------------------- traffic
def _traffic(ctx: dict) -> List[dict]:
    inp, spatial = ctx["inp"], ctx["spatial"]
    event = inp["event"]
    dims: List[dict] = []
    road_limits = [f"OSM road geometry only ({len(spatial.roads)} mapped road lines, {len(spatial.named_roads())} distinct names).",
                   "Proximity is straight-line distance; it does not mean a road is affected."]

    q = "Which mapped roads lie close to the event location?"
    if event is None:
        dims.append(_not_applicable("traffic.roads_near_event", "traffic", q, "No event location was chosen."))
    elif not event["inside_study_area"]:
        dims.append(_not_applicable("traffic.roads_near_event", "traffic", q,
                                    f"The event is {int(event['distance_outside_m'])} m outside the study area; road proximity is computed only inside it."))
    else:
        lat, lon = event["latitude"], event["longitude"]
        near250, near500 = spatial.roads_within(lat, lon, 250), spatial.roads_within(lat, lon, 500)
        s250, s500 = spatial.summarize(near250), spatial.summarize(near500)
        ctx["roads_near_event"] = near250
        dims.append(_dim("traffic.roads_near_event", "traffic", q, "answered", "derived",
                         f"Within 250 m: {s250['segments']} road segments ({s250['length_km']} km). Within 500 m: {s500['segments']} segments ({s500['length_km']} km).",
                         basis="Straight-line distance from the event point to OSM road polylines.", limitations=road_limits,
                         sources=["OSM roads"], values={"within_250m": s250, "within_500m": s500}))

    q = "Which roads does the event record name as affected?"
    if event is None or event["mode"] != "documented":
        dims.append(_not_applicable("traffic.documented_affected_roads", "traffic", q, "Only documented events carry a list of affected roads."))
    elif not event["affected_roads"]:
        dims.append(_not_estimable("traffic.documented_affected_roads", "traffic", q, "The event record names no affected roads.",
                                   "A verified list of affected roads for the event."))
    else:
        dims.append(_dim("traffic.documented_affected_roads", "traffic", q, "answered", "documented",
                         "Documented affected roads: " + ", ".join(event["affected_roads"]) + ".",
                         basis="Text recorded in the event record (names only, no geometry).",
                         limitations=["Names only: they are not matched to map geometry.", f"Verification status: {event['verification_status']}."],
                         sources=[f"Event record {event['event_id']}"]))

    q = "What happens to the mapped network if the assumed roads are closed?"
    if not inp["closed_roads"]:
        dims.append(_not_applicable("traffic.closure_assumption", "traffic", q, "No road closures were assumed."))
    else:
        closure = spatial.closure_impact(inp["closed_roads"])
        ctx["closure"] = closure
        if not closure["matched"]:
            dims.append(_not_estimable("traffic.closure_assumption", "traffic", q,
                                       "None of the named roads matches a named road in the OSM data.",
                                       "Named road geometry for the roads to close."))
        else:
            dims.append(_dim("traffic.closure_assumption", "traffic", q, "answered", "derived",
                             f"Assumed closures remove {closure['removed_segments']} segments ({closure['removed_length_km']} km), "
                             f"{closure['share_of_network_pct']}% of the {closure['network_length_km']} km mapped network.",
                             basis="Arithmetic on OSM road lengths for the named roads. Not a traffic model.",
                             limitations=["Does not assess detours, connectivity, capacity or congestion.",
                                          "Only named roads can be selected; most mapped roads have no name."],
                             sources=["OSM roads"], values={k: v for k, v in closure.items() if k != "segments"}))

    q = "How close are roads to the documented 2024 breach point (flood-related accessibility)?"
    if spatial.breach_points:
        b = spatial.breach_points[0]
        s250 = spatial.summarize(spatial.roads_within(b["latitude"], b["longitude"], 250))
        s500 = spatial.summarize(spatial.roads_within(b["latitude"], b["longitude"], 500))
        dims.append(_dim("traffic.roads_near_breach", "traffic", q, "answered", "derived",
                         f"Within 250 m of the documented breach point: {s250['segments']} segments ({s250['length_km']} km); within 500 m: {s500['segments']} ({s500['length_km']} km).",
                         basis="Distance from the documented breach point to OSM road polylines.",
                         limitations=["Proximity to a documented point, not an inundation map: it does not show which roads flood."] + road_limits[:1],
                         sources=["OSM roads", "APSDMA Budameru breach layer"], values={"within_250m": s250, "within_500m": s500}))
    else:
        dims.append(_not_estimable("traffic.roads_near_breach", "traffic", q, "No breach point layer is available.", "The APSDMA breach layer."))

    dims.append(_dim("traffic.sept2024_closure", "traffic", "What road disruption was documented in September 2024?", "analogue_only", "documented",
                     f"Documented: NH-65 was closed for about {facts.SEPT_2024['nh65_closure_hours']} hours during the September 2024 event.",
                     basis="Documented project record shown as an analogue.", data_window="2024-08-27 to 2024-09-04",
                     limitations=["Location of the closure is outside the study area; no street-level closure data for the study area."],
                     sources=facts.SEPT_2024["sources"]))

    dims.append(_not_estimable("traffic.congestion", "traffic", "How much congestion or delay could rainfall and the event cause?",
                               "There are no verified traffic observations (speeds, counts, congestion) for the study area.",
                               "Verified traffic observations such as speed, volume or travel-time data for the study area."))
    return dims


# ---------------------------------------------------------------------- parking
def _parking(ctx: dict) -> List[dict]:
    inp, spatial = ctx["inp"], ctx["spatial"]
    dims: List[dict] = []
    dims.append(_dim("parking.documented_event_parking", "parking", "What event-parking arrangements are documented?", "analogue_only", "documented",
                     f"Documented for {facts.EVENT_PARKING['event']}: {facts.EVENT_PARKING['designated_lots']}.",
                     basis="Documented news-report record shown as an analogue.",
                     limitations=[facts.EVENT_PARKING["kind"], "The documented event is outside the study area."],
                     sources=[facts.EVENT_PARKING["source"]]))
    n_parking = spatial.parking_feature_count()
    dims.append(_dim("parking.data_readiness", "parking", "What parking data exists for the study area?", "answered", "derived",
                     (f"{n_parking} parking-tagged features are mapped in OSM for the study area; no capacity or occupancy data exists."
                      if n_parking else
                      "0 verified parking features are mapped in OSM for the study area, and no capacity or occupancy data exists."),
                     basis="Count of parking-tagged OSM features and the parking data inventory.",
                     limitations=["Absence of data means the situation is unknown, not that no parking exists."],
                     sources=["OSM layers", "Parking data inventory"], values={"parking_tagged_osm_features": n_parking}))
    dims.append(_not_estimable("parking.demand", "parking", "How much parking demand, occupancy or overflow would result?",
                               "No verified parking locations, capacity or occupancy data exist, and event size is not modelled.",
                               "Verified parking locations with capacity, and occupancy observations."))
    dims.append(_not_estimable("parking.access", "parking", "Can people reach parking given rainfall and road conditions?",
                               "Accessibility needs parking locations and traffic conditions; neither is available.",
                               "Verified parking locations and traffic observations."))
    return dims


# --------------------------------------------------------------------- headlines
def _headline(domain: str, dims: List[dict], ctx: dict) -> dict:
    inp, series, concern = ctx["inp"], ctx["series"], ctx["concern"]
    rain, level = inp["rainfall_mm_per_day"], concern["concern_level"]
    by_id = {d["id"]: d for d in dims}
    if domain == "weather":
        hist = by_id.get("weather.history_frequency")
        if hist and hist["status"] == "answered":
            v = hist["values"]
            tail = f" {v['days_at_or_above']} of {v['days_in_series']} series days reached it."
        else:
            tail = " History is not estimable."
        sentence = f"{rain:g} mm/day: provisional {level} indicator." + tail
        chip, evidence = f"Indicator {level}", "rule_based"
    elif domain == "flood":
        area = ctx["spatial"].hazard_for_study_area()
        near = [v["nearest_m"] for v in area.values() if v["nearest_m"] is not None]
        overlap = any(v["overlaps_study_area"] for v in area.values())
        where = ("A mapped hazard polygon overlaps the study area." if overlap else
                 (f"Nearest mapped hazard polygon is {min(near) / 1000:.1f} km from the study area." if near else "No hazard layers loaded."))
        sentence = f"Provisional {level} rainfall indicator. {where} Flood depth not estimable."
        chip, evidence = f"Indicator {level}", "rule_based"
    elif domain == "traffic":
        near = by_id.get("traffic.roads_near_event")
        closure = by_id.get("traffic.closure_assumption")
        if closure and closure["status"] == "answered":
            c = closure["values"]
            sentence = f"Assumed closures remove {c['removed_length_km']} km ({c['share_of_network_pct']}% of the mapped network). Congestion not estimable."
        elif near and near["status"] == "answered":
            sentence = f"{near['values']['within_250m']['segments']} road segments lie within 250 m of the event. Congestion and delay not estimable."
        else:
            sentence = "Road-network facts only. Congestion and delay are not estimable: no traffic observations exist."
        chip, evidence = "Not estimable: congestion", "derived"
    else:
        sentence = "Demand, occupancy and overflow are not estimable: no verified parking data exists."
        chip, evidence = "Not estimable", None
    return {"chip": chip, "sentence": _clip(sentence), "evidence_type": evidence}


# --------------------------------------------------- baseline and comparison
def _baseline(ctx: dict) -> dict:
    series, spatial, providers = ctx["series"], ctx["spatial"], ctx["providers"]
    out: dict = {"note": "Baseline is the latest observed day in the rainfall series, not a forecast.",
                 "network_length_km": round(spatial.total_length_m / 1000.0, 2)}
    if series is None:
        out.update({"rainfall": None, "indicator": None})
        return out
    d, mm = series.latest()
    out["rainfall"] = {"date": d.isoformat(), "mm": mm, "source": series.source_file}
    out["indicator"] = providers.concern(mm)["concern_level"]
    return out


def _comparison(ctx: dict, domains: Dict[str, dict]) -> List[dict]:
    inp, concern, base = ctx["inp"], ctx["concern"], _baseline(ctx)
    rain = inp["rainfall_mm_per_day"]
    rows: List[dict] = []
    if base.get("rainfall"):
        b = base["rainfall"]
        rows.append({"domain": "weather", "metric": "Daily rainfall (mm)", "baseline": f"{b['mm']:g} ({b['date']})",
                     "scenario": f"{rain:g}", "change": f"{rain - b['mm']:+.1f} mm", "evidence_type": "derived",
                     "note": "Arithmetic difference between the scenario input and the latest observed day."})
        rows.append({"domain": "flood", "metric": "Provisional rainfall indicator", "baseline": base["indicator"],
                     "scenario": concern["concern_level"],
                     "change": "unchanged" if base["indicator"] == concern["concern_level"] else f"{base['indicator']} to {concern['concern_level']}",
                     "evidence_type": "rule_based", "note": PROVISIONAL_NOTE})
    else:
        rows.append({"domain": "weather", "metric": "Daily rainfall (mm)", "baseline": "Not estimable", "scenario": f"{rain:g}",
                     "change": "Not estimable", "evidence_type": None, "note": "No rainfall series is available for a baseline."})
    closure = ctx.get("closure")
    total = base["network_length_km"]
    if closure and closure["matched"]:
        rows.append({"domain": "traffic", "metric": "Mapped road network (km)", "baseline": f"{total:g}",
                     "scenario": f"{total - closure['removed_length_km']:.2f}", "change": f"-{closure['removed_length_km']} km",
                     "evidence_type": "derived", "note": "Assumed closures only; not a traffic model."})
    else:
        rows.append({"domain": "traffic", "metric": "Mapped road network (km)", "baseline": f"{total:g}", "scenario": f"{total:g}",
                     "change": "no closure assumed", "evidence_type": "derived", "note": "No closures were assumed or none matched a named road."})
    rows.append({"domain": "traffic", "metric": "Congestion and delay", "baseline": "Not estimable", "scenario": "Not estimable",
                 "change": "Not estimable", "evidence_type": None, "note": "No verified traffic observations exist."})
    rows.append({"domain": "parking", "metric": "Parking demand and occupancy", "baseline": "Not estimable", "scenario": "Not estimable",
                 "change": "Not estimable", "evidence_type": None, "note": "No verified parking data exists."})
    return rows


# ------------------------------------------------------------------ spatial
def _spatial(ctx: dict) -> dict:
    inp, spatial = ctx["inp"], ctx["spatial"]
    event = inp["event"]
    features: List[dict] = []

    def point(lat, lon, layer, owner, label, **extra):
        features.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [lon, lat]},
                         "properties": {"layer": layer, "domain_owner": owner, "label": label, **extra}})

    if event and event.get("latitude") is not None:
        point(event["latitude"], event["longitude"], "event_location", "shared", event["name"] or "Event",
              outside_study_area=not event["inside_study_area"])
    for b in spatial.breach_points:
        point(b["latitude"], b["longitude"], "breach_point", "flood", b["label"])
    if event and event["inside_study_area"]:
        hz = spatial.hazard_for_point(event["latitude"], event["longitude"])
        best = min((v for v in hz.values() if v["nearest_point"]), key=lambda v: v["nearest_m"], default=None)
        if best and not best["inside"]:
            n = best["nearest_point"]
            features.append({"type": "Feature", "geometry": {"type": "LineString", "coordinates": [
                [event["longitude"], event["latitude"]], [n["longitude"], n["latitude"]]]},
                "properties": {"layer": "nearest_hazard_link", "domain_owner": "flood",
                               "label": f"Nearest mapped hazard polygon: {best['nearest_m']:g} m"}})
        for road, dist in (ctx.get("roads_near_event") or [])[:150]:
            features.append({"type": "Feature", "geometry": {"type": "LineString", "coordinates": [list(c) for c in road.coords]},
                             "properties": {"layer": "roads_near_event", "domain_owner": "traffic",
                                            "label": road.name or road.highway, "highway": road.highway, "distance_m": round(dist)}})
    closure = ctx.get("closure")
    if closure:
        for road in closure["segments"]:
            features.append({"type": "Feature", "geometry": {"type": "LineString", "coordinates": [list(c) for c in road.coords]},
                             "properties": {"layer": "closed_roads", "domain_owner": "traffic", "label": road.name, "highway": road.highway}})
    return {"type": "FeatureCollection", "features": features}


# --------------------------------------------------------------- explanation
def _explanation(inp: dict, domains: Dict[str, dict], ctx: dict) -> Dict[str, List[dict]]:
    event = inp["event"]
    event_text = "no event" if not event else f"{event['name']} ({event['mode']}, {event['event_type']})"
    out: Dict[str, List[dict]] = {}
    for name, block in domains.items():
        steps = [{
            "title": "Scenario inputs used",
            "outcome": f"Rainfall {inp['rainfall_mm_per_day']:g} mm/day on {inp['date'].isoformat()}; {event_text}; "
                       f"{len(inp['closed_roads'])} assumed road closure(s).",
            "how": "Inputs were validated: rainfall range, date format and event location inside the study area.",
            "evidence_type": None, "limitations": [], "data_window": "",
        }]
        for d in block["dimensions"]:
            outcome = d["summary"] if d["status"] in ("answered", "analogue_only") else (d["reason"] or d["summary"])
            steps.append({"title": d["question"], "status": d["status"], "outcome": outcome,
                          "how": d["basis"] or d["reason"], "evidence_type": d["evidence_type"],
                          "limitations": d["limitations"], "data_window": d["data_window"],
                          "enable_with": d["enable_with"], "sources": d["sources"]})
        steps.append({"title": "What this assessment does not do", "outcome": (
            "It does not use a trained model, simulate traffic or flooding, or estimate anything marked Not estimable. "
            "Thresholds are provisional and not an official warning."), "how": "", "evidence_type": None,
            "limitations": [], "data_window": ""})
        out[name] = steps
    return out


def _indicators(ctx: dict) -> List[dict]:
    level = ctx["concern"]["concern_level"]
    if level == "NONE":
        return []
    return [{"id": f"scenario-rainfall-{level.lower()}", "kind": "provisional_indicator", "scope": "scenario",
             "domains": ["weather", "flood"], "indicator_level": level, "severity": None,
             "message": f"Scenario rainfall reaches the provisional {level} indicator threshold.",
             "official_warning": False, "disclaimer": PROVISIONAL_NOTE}]
