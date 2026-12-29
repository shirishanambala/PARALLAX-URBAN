"""Shared intelligence endpoints (role-projected).

GET /api/intelligence/signals     cross-module insight cards for the caller's Overview
GET /api/intelligence/readiness   data-readiness matrix across all modules
GET /api/intelligence/study-area  the single study area definition
"""

from __future__ import annotations

from fastapi import APIRouter, Request
from starlette.concurrency import run_in_threadpool
from starlette.responses import JSONResponse

from ..core import study_area
from ..services.adapters import build_providers
from ..services.intelligence_service import build_readiness, build_signals
from ..services.projection import project_readiness, project_signals

router = APIRouter(prefix="/api/intelligence", tags=["Shared intelligence"])


def _manager(request: Request):
    return getattr(request.state, "manager", None)


async def signals(request: Request):
    manager = _manager(request)
    if manager is None:
        return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)
    items = await run_in_threadpool(lambda: build_signals(build_providers()))
    return JSONResponse({"signals": project_signals(items, manager.role),
                         "note": "Detail is shown for your own domain and shared reference data; other domains show headlines only."})


async def readiness(request: Request):
    manager = _manager(request)
    if manager is None:
        return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)
    matrix = await run_in_threadpool(lambda: build_readiness(build_providers()))
    return JSONResponse(project_readiness(matrix, manager.role))


async def study_area_info(request: Request):
    if _manager(request) is None:
        return JSONResponse({"detail": "Authentication required.", "code": "unauthenticated"}, status_code=401)
    return JSONResponse({"name": study_area.NAME, "short_name": study_area.SHORT_NAME, "bbox": study_area.BBOX,
                         "center": study_area.CENTER, "area_km2": study_area.AREA_KM2, "boundary_note": study_area.BOUNDARY_NOTE,
                         "count": 1})


router.add_api_route("/signals", signals, methods=["GET"], response_model=None)
router.add_api_route("/readiness", readiness, methods=["GET"], response_model=None)
router.add_api_route("/study-area", study_area_info, methods=["GET"], response_model=None)
