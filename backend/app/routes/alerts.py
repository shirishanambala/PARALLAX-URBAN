"""Derived alert endpoints (role-projected, with acknowledgement).

GET  /api/alerts                          alerts for the caller's domain (+ rainfall context)
POST /api/alerts/{alert_id}/acknowledge   record that the caller's role acknowledged an alert
"""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Request
from starlette.concurrency import run_in_threadpool
from starlette.responses import JSONResponse

from ..auth.runtime import get_auth_service
from ..services.adapters import build_providers
from ..services.alert_service import evaluate_alerts
from ..services.projection import project_alerts, role_domain
from ..services.scenario_engine import PROVISIONAL_NOTE

router = APIRouter(prefix="/api/alerts", tags=["Alerts"])


def _manager(request: Request):
    return getattr(request.state, "manager", None)


async def list_alerts(request: Request):
    manager = _manager(request)
    if manager is None:
        return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)
    alerts = await run_in_threadpool(lambda: evaluate_alerts(build_providers()))
    acks = get_auth_service().acknowledgements(manager.role)
    return JSONResponse({
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "alerts": project_alerts(alerts, manager.role, acks),
        "thresholds_provisional": True,
        "note": PROVISIONAL_NOTE,
        "rules_evaluated": ["RAIN-FORECAST", "FORECAST-DOWN", "SERIES-STALE", "SERIES-GAP", "EVENT-ACTIVE", "TRAFFIC-DATA", "PARKING-DATA"],
    })


async def acknowledge(request: Request):
    manager = _manager(request)
    if manager is None:
        return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)
    alert_id = request.path_params.get("alert_id", "")
    alerts = await run_in_threadpool(lambda: evaluate_alerts(build_providers()))
    own = role_domain(manager.role)
    match = next((a for a in alerts if a["id"] == alert_id and own in a["domains"]), None)
    if match is None:
        return JSONResponse({"detail": "No such active alert for your role.", "code": "not_found"}, status_code=404)
    at = get_auth_service().acknowledge_alert(alert_id, manager.role, manager.manager_id)
    return JSONResponse({"success": True, "alert_id": alert_id,
                         "acknowledgement": {"acknowledged": True, "by": manager.manager_id,
                                             "at": at}})


router.add_api_route("", list_alerts, methods=["GET"], response_model=None)
router.add_api_route("/{alert_id}/acknowledge", acknowledge, methods=["POST"], response_model=None)
