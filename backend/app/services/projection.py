"""Role projection: the ONE place that decides what each manager may see.

The engine and the intelligence service compute across every module. This module then
builds each response from an explicit allow-list: the caller's own domain in full, and
only headline-level information for other domains. Fields not listed here are never
copied, so a new field added to the engine stays hidden until someone opts it in.
"""

from __future__ import annotations

from typing import Dict, List

DOMAINS = ("weather", "flood", "traffic", "parking")
ROLE_DOMAIN = {
    "weather_manager": "weather",
    "flood_manager": "flood",
    "traffic_manager": "traffic",
    "parking_manager": "parking",
}
SHARED_MODULES = ("events", "gis")  # reference data every manager may read in full


def role_domain(role: str) -> str:
    return ROLE_DOMAIN[role]


# ------------------------------------------------------------------- scenario
def project_assessment(full: dict, role: str) -> dict:
    own = role_domain(role)
    domains: Dict[str, dict] = {}
    for name in DOMAINS:
        block = full["domains"][name]
        entry = {
            "domain": name,
            "is_own": name == own,
            "headline": {k: block["headline"].get(k) for k in ("chip", "sentence", "evidence_type")},
            "coverage": dict(block["coverage"]),
        }
        if name == own:
            entry["dimensions"] = block["dimensions"]
        domains[name] = entry

    base = full["baseline"]
    baseline = {"note": base["note"]}
    if own in ("weather", "flood"):
        baseline["rainfall"] = base.get("rainfall")
        baseline["indicator"] = base.get("indicator")
    if own == "traffic":
        baseline["network_length_km"] = base.get("network_length_km")

    return {
        "viewer": {"role": role, "domain": own},
        "scenario": full["scenario"],
        "generated_at": full["generated_at"],
        "data_through": full["data_through"],
        "labels": full["labels"],
        "warnings": list(full["warnings"]),
        "baseline": baseline,
        "comparison": [r for r in full["comparison"] if r["domain"] == own],
        "domains": domains,
        "spatial": {"type": "FeatureCollection",
                    "features": [f for f in full["spatial"]["features"]
                                 if f["properties"]["domain_owner"] in ("shared", own)]},
        "explanation": {own: full["explanation"][own]},
        "indicators": [i for i in full["indicators"]],
    }


# ---------------------------------------------------------------- intelligence
def project_signals(signals: List[dict], role: str) -> List[dict]:
    own = role_domain(role)
    out = []
    for s in signals:
        full_detail = s["domain"] in (own, *SHARED_MODULES)
        out.append({
            "id": s["id"], "domain": s["domain"], "title": s["title"], "status": s["status"],
            "evidence_type": s["evidence_type"], "as_of": s["as_of"], "modules": list(s["modules"]),
            "is_own": s["domain"] == own,
            "detail": s["detail"] if full_detail else None,
        })
    # own-domain and shared items first, then context from other modules
    out.sort(key=lambda s: (0 if s["is_own"] else 1 if s["domain"] in SHARED_MODULES else 2))
    return out


def project_readiness(matrix: dict, role: str) -> dict:
    own = role_domain(role)
    rows = []
    for row in matrix["rows"]:
        full_detail = row["module"] in (own, *SHARED_MODULES)
        cells = {}
        for column, cell in row["cells"].items():
            cells[column] = dict(cell) if full_detail else {"status": cell["status"]}
        rows.append({"module": row["module"], "label": row["label"], "is_own": row["module"] == own,
                     "detail_visible": full_detail, "cells": cells})
    return {"columns": matrix["columns"], "rows": rows, "generated_at": matrix["generated_at"],
            "note": "Other managers' rows show status only."}


# --------------------------------------------------------------------- alerts
def project_alerts(alerts: List[dict], role: str, acknowledgements: Dict[str, dict]) -> List[dict]:
    own = role_domain(role)
    out = []
    for a in alerts:
        ack = acknowledgements.get(a["id"])
        ack_info = {"acknowledged": bool(ack), "by": ack["by"] if ack else None, "at": ack["at"] if ack else None}
        if own in a["domains"]:
            out.append({**a, "context_only": False, "acknowledgement": ack_info})
        elif a["kind"] == "provisional_indicator":
            # Rainfall indicators are shared context; other managers see the headline only.
            out.append({
                "id": a["id"], "rule_id": a["rule_id"], "kind": a["kind"], "domains": a["domains"],
                "title": a["title"], "message": a["message"], "indicator_level": a["indicator_level"],
                "severity": None, "status": a["status"], "triggered_at": a["triggered_at"],
                "official_warning": False, "disclaimer": a["disclaimer"], "context_only": True,
                "acknowledgement": None,
            })
    return out
