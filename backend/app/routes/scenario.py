"""What-if scenario endpoints (role-projected).

GET  /api/scenario/options  - what the scenario form may offer (limits, presets, events, named roads)
POST /api/scenario/assess   - run a scenario; the response is projected to the caller's role
"""

from __future__ import annotations

from fastapi import APIRouter, Request
from starlette.concurrency import run_in_threadpool
from starlette.responses import JSONResponse

from ..auth.runtime import get_auth_service
from ..core import study_area
from ..services.adapters import build_providers
from ..services.projection import project_assessment
from ..services.scenario_engine import (EVENT_TYPES, FORECAST_DAYS, RAINFALL_MAX_MM, UNSUPPORTED_INPUTS,
                                        ValidationError, assess, validate_input, PROVISIONAL_NOTE)

router = APIRouter(prefix="/api/scenario", tags=["Scenario"])


def _unauthenticated():
    return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)


async def scenario_options(request: Request):
    if getattr(request.state, "manager", None) is None:
        return _unauthenticated()

    def build():
        p = build_providers()
        series, spatial = p.series(), p.spatial()
        thresholds = p.concern(0.0).get("thresholds", {})
        presets = [{"label": f"{thresholds[k]:g} mm/day: provisional {k} indicator", "value": thresholds[k], "kind": "rule_based"}
                   for k in ("LOW", "MEDIUM", "HIGH") if k in thresholds]
        if series is not None:
            d, mm = series.maximum()
            presets.append({"label": f"{mm:g} mm/day: highest day in the series ({d.isoformat()})", "value": mm, "kind": "derived"})
        events = []
        for e in p.events():
            loc = e.get("location") or {}
            lat, lon = loc.get("latitude"), loc.get("longitude")
            events.append({
                "id": e.get("id"), "name": e.get("name"), "event_type": e.get("event_type"),
                "event_status": e.get("event_status"), "start_time": e.get("start_time"),
                "location_name": loc.get("name"), "latitude": lat, "longitude": lon,
                "inside_study_area": study_area.in_bbox(lat, lon) if lat is not None else False,
                "distance_outside_m": round(study_area.distance_to_bbox_m(lat, lon)) if lat is not None else None,
                "affected_roads": e.get("affected_roads") or [],
            })
        return {
            "study_area": {"name": study_area.NAME, "bbox": study_area.BBOX, "center": study_area.CENTER},
            "rainfall": {"min_exclusive": 0, "max": RAINFALL_MAX_MM, "unit": "mm per day", "presets": presets,
                         "thresholds_provisional": True, "note": PROVISIONAL_NOTE},
            "date": {"forecast_days": FORECAST_DAYS},
            "event_types": list(EVENT_TYPES),
            "documented_events": events,
            "named_roads": spatial.named_roads(),
            "unsupported_parameters": [{"field": "event_size", "reason": UNSUPPORTED_INPUTS["event_size"]},
                                       {"field": "parking_capacity_change", "reason": UNSUPPORTED_INPUTS["parking_capacity_change_pct"]}],
        }

    return JSONResponse(await run_in_threadpool(build))


async def scenario_assess(request: Request):
    manager = getattr(request.state, "manager", None)
    if manager is None:
        return _unauthenticated()
    service = get_auth_service()
    if not service.scenario_limiter.check_and_hit(manager.manager_id):
        return JSONResponse({"detail": "Too many scenario runs. Wait a minute and try again.", "code": "rate_limited"},
                            status_code=429, headers={"Retry-After": "60"})
    try:
        body = await request.json()
    except Exception:
        return JSONResponse({"detail": "Request body must be JSON.", "code": "bad_request"}, status_code=400)

    def run():
        providers = build_providers()
        inp = validate_input(body, providers)
        return project_assessment(assess(inp, providers), manager.role), inp

    try:
        result, inp = await run_in_threadpool(run)
    except ValidationError as exc:
        return JSONResponse({"detail": "Invalid scenario input.", "code": "validation_failed", "errors": exc.errors}, status_code=422)
    mode = inp["event"]["mode"] if inp["event"] else "none"
    service.audit("scenario_run", manager.manager_id, manager.role, request.client.host if request.client else "",
                  f"rain={inp['rainfall_mm_per_day']:g} date={inp['date'].isoformat()} event={mode} closures={len(inp['closed_roads'])}")
    return JSONResponse(result)


router.add_api_route("/options", scenario_options, methods=["GET"], response_model=None, summary="Scenario form options")
router.add_api_route("/assess", scenario_assess, methods=["POST"], response_model=None, summary="Run a what-if scenario")
