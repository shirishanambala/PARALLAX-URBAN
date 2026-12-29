"""Rainfall series endpoint used by the Weather and Flood dashboards.

GET /api/prediction/rainfall/series?start=YYYY-MM-DD&end=YYYY-MM-DD
Returns the daily rainfall values from the local CSV (extended file when present) plus
coverage information (data-through date and any gaps). Gaps are reported, never filled.
"""

from __future__ import annotations

from datetime import date, datetime, timezone

from fastapi import APIRouter, Request
from starlette.responses import JSONResponse

from ..services.rainfall_series import load_rainfall_series

router = APIRouter(prefix="/api/prediction", tags=["Prediction"])


async def rainfall_series(request: Request):
    series = load_rainfall_series()
    if series is None:
        return JSONResponse({"success": False, "error": "No rainfall series file is available."}, status_code=404)
    try:
        start = date.fromisoformat(request.query_params["start"]) if "start" in request.query_params else series.data_from
        end = date.fromisoformat(request.query_params["end"]) if "end" in request.query_params else series.data_through
    except ValueError:
        return JSONResponse({"success": False, "error": "start and end must be ISO dates (YYYY-MM-DD)."}, status_code=422)
    rows = [{"date": d.isoformat(), "mm": mm} for d, mm in sorted(series.values.items()) if start <= d <= end]
    return JSONResponse({
        "success": True, "units": "mm", "data_type": "daily_precipitation_sum",
        "info": series.info(datetime.now(timezone.utc).astimezone().date()),
        "provenance": "Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis), processed CSV",
        "limitations": ["Reanalysis data, not ground gauge measurements.", "Single grid point; roughly 11 km resolution.",
                        "Days not present in the file are missing, not zero."],
        "daily": rows,
    })


router.add_api_route("/rainfall/series", rainfall_series, methods=["GET"], response_model=None)
