"""GET /api/flood/evidence - the historical flood evidence register (Flood Manager only).

Reads the register (data/processed/flood/evidence/flood_evidence_register.json) and, when
present, the download log written by scripts/fetch_flood_evidence.py, so the status of each
source ("catalogued, not downloaded" or "downloaded") is always truthful.
"""

from __future__ import annotations

import json

from fastapi import APIRouter, Request
from starlette.responses import JSONResponse

from ..core.config import PROJECT_ROOT

router = APIRouter(prefix="/api/flood", tags=["Flood"])

REGISTER = PROJECT_ROOT / "data" / "processed" / "flood" / "evidence" / "flood_evidence_register.json"
LOG = PROJECT_ROOT / "data" / "raw" / "flood" / "evidence" / "download_log.json"


async def evidence(request: Request):
    if not REGISTER.exists():
        return JSONResponse({"success": False, "error": "Evidence register not found."}, status_code=404)
    register = json.loads(REGISTER.read_text(encoding="utf-8"))
    downloaded = {}
    if LOG.exists():
        for rec in json.loads(LOG.read_text(encoding="utf-8")):
            if rec.get("result") in ("downloaded", "skipped_exists"):
                downloaded[rec["id"]] = rec
    for source in register["sources"]:
        rec = downloaded.get(source["id"])
        if rec and (LOG.parent / rec["file"]).exists():
            source["status"] = "downloaded_not_georeferenced"
            source["local_file"] = f"data/raw/flood/evidence/{rec['file']}"
            source["sha256"] = rec.get("sha256")
    register["success"] = True
    return JSONResponse(register)


router.add_api_route("/evidence", evidence, methods=["GET"], response_model=None)
