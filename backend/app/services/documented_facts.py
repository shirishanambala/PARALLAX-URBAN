"""Documented facts about the September 2024 floods and event parking, kept in ONE place.

These are not computed: they are statements recorded in the project's own services and
documents (`routes/flood.py` /history, `prediction_service.py`, `traffic_service.py`,
`parking_service.py`). A test checks that each value still appears in those files, so
this module cannot silently drift from the project's records.

Careful reading matters here:
 * 177.2 mm is a DAILY figure (Prakasam Barrage, 2024-08-31).
 * 334.2 mm is a Vijayawada city figure attached to the event window 2024-08-27 to
   2024-09-04. It is NOT a daily value and must never be used as a "mm per day" preset.
"""

from __future__ import annotations

SEPT_2024 = {
    "event_window": {"start": "2024-08-27", "end": "2024-09-04"},
    "peak_daily_rainfall": {"value_mm": 177.2, "date": "2024-08-31", "where": "Prakasam Barrage",
                            "kind": "daily gauge figure as recorded in the project"},
    "city_event_total": {"value_mm": 334.2, "where": "Vijayawada city",
                         "kind": "event-period figure as recorded in the project (not a daily value)"},
    "nh65_closure_hours": 30,
    "budameru": {"peak_discharge": "1,550 m3/s", "breach_location": "Velagaleru Head Regulator"},
    "sources": ["Project record: backend flood route /api/flood/history",
                "Project record: traffic and prediction services (NH-65 closure, event reference)"],
}

EVENT_PARKING = {
    "event": "Dasara (Navaratri) festival at Indrakeeladri",
    "designated_lots": "40+ designated parking areas",
    "kind": "documented from news reports; no lot geometry, capacity or occupancy available",
    "source": "Project record: parking service event parking facts",
}

# Substrings that must still be present in the project files (checked by the test-suite).
DRIFT_CHECKS = [
    ("backend/app/routes/flood.py", "177.2 mm on 2024-08-31"),
    ("backend/app/routes/flood.py", "334.2 mm (957.6% excess)"),
    ("backend/app/routes/flood.py", "2024-08-27 to 2024-09-04"),
    ("backend/app/services/prediction_service.py", "NH-65 closure for 30 hours"),
    ("backend/app/services/parking_service.py", "40+ designated parking areas"),
]
