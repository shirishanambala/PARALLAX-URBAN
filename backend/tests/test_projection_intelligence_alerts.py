import json
import unittest

import engine_helpers as eh
import helpers  # noqa: F401
from app.services.alert_service import evaluate_alerts
from app.services.intelligence_service import build_readiness, build_signals
from app.services.projection import (DOMAINS, ROLE_DOMAIN, project_alerts, project_assessment, project_readiness,
                                     project_signals)
from app.services.scenario_engine import assess, validate_input

ROLES = list(ROLE_DOMAIN)
HYP = {"mode": "hypothetical", "event_type": "festival", "latitude": 16.539, "longitude": 80.645}


def full_assessment(**payload):
    p = eh.providers(events=[eh.EVENT_INSIDE])
    body = {"rainfall_mm_per_day": 120, "date": "2026-12-20", "event": HYP, "closed_roads": []}
    body.update(payload)
    return assess(validate_input(body, p), p)


class ProjectionLeakTests(unittest.TestCase):
    """Each manager must get full detail only for their own domain."""

    def setUp(self):
        self.full = full_assessment()

    def test_foreign_domains_expose_headline_and_counts_only(self):
        for role in ROLES:
            out = project_assessment(self.full, role)
            own = ROLE_DOMAIN[role]
            for name in DOMAINS:
                block = out["domains"][name]
                if name == own:
                    self.assertTrue(block["is_own"])
                    self.assertGreater(len(block["dimensions"]), 0)
                else:
                    self.assertFalse(block["is_own"])
                    self.assertEqual(set(block), {"domain", "is_own", "headline", "coverage"}, f"{role} sees extra keys for {name}")
                    self.assertEqual(set(block["headline"]), {"chip", "sentence", "evidence_type"})

    def test_explanation_comparison_and_spatial_are_own_domain_only(self):
        for role in ROLES:
            own = ROLE_DOMAIN[role]
            out = project_assessment(self.full, role)
            self.assertEqual(set(out["explanation"]), {own})
            self.assertEqual({r["domain"] for r in out["comparison"]}, {own} if out["comparison"] else set())
            for feature in out["spatial"]["features"]:
                self.assertIn(feature["properties"]["domain_owner"], ("shared", own))

    def test_only_traffic_gets_road_geometry_and_only_flood_gets_hazard_link(self):
        layers = {role: {f["properties"]["layer"] for f in project_assessment(self.full, role)["spatial"]["features"]} for role in ROLES}
        self.assertIn("roads_near_event", layers["traffic_manager"])
        self.assertIn("nearest_hazard_link", layers["flood_manager"])
        for role in ("weather_manager", "parking_manager"):
            self.assertEqual(layers[role], {"event_location"})
        self.assertNotIn("roads_near_event", layers["flood_manager"])
        self.assertNotIn("nearest_hazard_link", layers["traffic_manager"])

    def test_baseline_fields_follow_domain(self):
        keys = {role: set(project_assessment(self.full, role)["baseline"]) for role in ROLES}
        self.assertEqual(keys["weather_manager"], {"note", "rainfall", "indicator"})
        self.assertEqual(keys["flood_manager"], {"note", "rainfall", "indicator"})
        self.assertEqual(keys["traffic_manager"], {"note", "network_length_km"})
        self.assertEqual(keys["parking_manager"], {"note"})

    def test_foreign_domain_text_contains_no_raw_values_dicts(self):
        out = project_assessment(self.full, "parking_manager")
        for name in ("weather", "flood", "traffic"):
            blob = json.dumps(out["domains"][name])
            self.assertNotIn('"values"', blob)
            self.assertNotIn('"dimensions"', blob)
            self.assertNotIn("series_max_mm", blob)

    def test_allow_list_blocks_new_unlisted_fields(self):
        self.full["secret_new_field"] = {"x": 1}
        self.full["domains"]["weather"]["debug_dump"] = [1, 2]
        for role in ROLES:
            out = project_assessment(self.full, role)
            self.assertNotIn("secret_new_field", out)
            for block in out["domains"].values():
                self.assertNotIn("debug_dump", block)

    def test_projection_does_not_mutate_the_full_assessment(self):
        before = json.dumps(self.full, sort_keys=True)
        for role in ROLES:
            project_assessment(self.full, role)
        self.assertEqual(json.dumps(self.full, sort_keys=True), before)

    def test_projected_output_is_json_safe(self):
        for role in ROLES:
            json.dumps(project_assessment(self.full, role), allow_nan=False)


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.matrix = build_readiness(eh.providers(events=[eh.EVENT_INSIDE, eh.EVENT_OUTSIDE]))

    def cell(self, module, column):
        row = next(r for r in self.matrix["rows"] if r["module"] == module)
        return row["cells"][column]

    def test_shape(self):
        self.assertEqual([r["module"] for r in self.matrix["rows"]], ["weather", "flood", "traffic", "parking", "events", "gis"])
        for row in self.matrix["rows"]:
            self.assertEqual(set(row["cells"]), {"live_feed", "history", "spatial_layer", "documented_context", "prediction_inputs"})

    def test_missing_data_is_reported_as_unavailable(self):
        for module in ("traffic", "parking"):
            self.assertEqual(self.cell(module, "live_feed")["status"], "unavailable")
            self.assertEqual(self.cell(module, "history")["status"], "unavailable")
            self.assertEqual(self.cell(module, "prediction_inputs")["status"], "unavailable")
            self.assertTrue(self.cell(module, "live_feed")["enable_with"])
        self.assertEqual(self.cell("parking", "spatial_layer")["status"], "unavailable")
        self.assertEqual(self.cell("flood", "live_feed")["status"], "unavailable")
        self.assertEqual(self.cell("traffic", "spatial_layer")["status"], "ready")

    def test_flood_spatial_cell_states_the_real_geometry_finding(self):
        detail = self.cell("flood", "spatial_layer")["detail"]
        self.assertIn("do not overlap", detail)

    def test_stale_series_makes_weather_history_partial(self):
        self.assertEqual(self.cell("weather", "history")["status"], "partial")

    def test_projection_hides_other_rows_detail(self):
        for role in ROLES:
            own = ROLE_DOMAIN[role]
            out = project_readiness(self.matrix, role)
            for row in out["rows"]:
                visible = row["module"] in (own, "events", "gis")
                self.assertEqual(row["detail_visible"], visible)
                for cell in row["cells"].values():
                    self.assertEqual("detail" in cell, visible, f"{role}/{row['module']}")


class SignalTests(unittest.TestCase):
    def test_live_forecast_signal_and_error_state(self):
        ok = build_signals(eh.providers(forecast=eh.forecast_ok("2026-12-15", 120.0)))
        f = next(s for s in ok if s["id"] == "forecast-rain")
        self.assertEqual((f["status"], f["evidence_type"]), ("ok", "live"))
        self.assertEqual(f["detail"]["indicator"], "MEDIUM")
        bad = next(s for s in build_signals(eh.providers(forecast=eh.FORECAST_DOWN)) if s["id"] == "forecast-rain")
        self.assertEqual(bad["status"], "error")
        self.assertIn("could not be retrieved", bad["title"])

    def test_no_upcoming_events_is_stated_honestly(self):
        nxt = next(s for s in build_signals(eh.providers()) if s["id"] == "next-event")
        self.assertIn("No upcoming events", nxt["title"])

    def test_upcoming_event_is_reported(self):
        nxt = next(s for s in build_signals(eh.providers(events=[eh.EVENT_ACTIVE])) if s["id"] == "next-event")
        self.assertIn("Upcoming Fair", nxt["title"])

    def test_projection_gives_detail_only_for_own_and_shared(self):
        signals = build_signals(eh.providers(forecast=eh.forecast_ok("2026-12-15", 60)))
        for role in ROLES:
            own = ROLE_DOMAIN[role]
            for s in project_signals(signals, role):
                allowed = s["domain"] in (own, "events", "gis")
                self.assertEqual(s["detail"] is not None, allowed, f"{role}:{s['id']}")


class AlertTests(unittest.TestCase):
    def alerts(self, **kw):
        return evaluate_alerts(eh.providers(**kw))

    def test_rain_indicator_from_forecast_is_provisional_and_not_official(self):
        alerts = self.alerts(forecast=eh.forecast_ok("2026-12-16", 120.0))
        rain = [a for a in alerts if a["rule_id"] == "RAIN-FORECAST"]
        self.assertEqual(len(rain), 1)
        a = rain[0]
        self.assertEqual((a["indicator_level"], a["id"]), ("MEDIUM", "rain-2026-12-16-medium"))
        self.assertIsNone(a["severity"])
        self.assertFalse(a["official_warning"])
        self.assertIn("provisional", a["disclaimer"].lower())
        self.assertEqual(a["evidence"]["threshold_mm"], 100.0)
        self.assertEqual(set(a["domains"]), {"weather", "flood"})
        self.assertTrue(a["triggered_at"] and a["source"] and a["location"]["name"])

    def test_below_threshold_rain_creates_no_alert(self):
        self.assertEqual([a for a in self.alerts(forecast=eh.forecast_ok("2026-12-16", 10.0)) if a["rule_id"] == "RAIN-FORECAST"], [])

    def test_forecast_failure_becomes_a_data_notice_not_silence(self):
        down = [a for a in self.alerts(forecast=eh.FORECAST_DOWN) if a["rule_id"] == "FORECAST-DOWN"]
        self.assertEqual(len(down), 1)
        self.assertEqual(down[0]["kind"], "data_notice")

    def test_series_notices(self):
        from datetime import date
        series = eh.make_series(end=date(2025, 3, 31), skip=[(date(2023, 1, 1), date(2023, 1, 10))])
        rules = {a["rule_id"] for a in self.alerts(series=series, forecast=eh.FORECAST_DOWN)}
        self.assertTrue({"SERIES-STALE", "SERIES-GAP"} <= rules)

    def test_no_severity_is_ever_assigned(self):
        for a in self.alerts(events=[eh.EVENT_ACTIVE], forecast=eh.forecast_ok("2026-12-16", 250.0)):
            self.assertIsNone(a["severity"])
            self.assertFalse(a["official_warning"])

    def test_event_advisory_only_for_unfinished_events(self):
        rules = [a["rule_id"] for a in self.alerts(events=[eh.EVENT_INSIDE, eh.EVENT_ACTIVE], forecast=eh.FORECAST_DOWN)]
        self.assertEqual(rules.count("EVENT-ACTIVE"), 1)

    def test_projection_by_role(self):
        alerts = self.alerts(events=[eh.EVENT_ACTIVE], forecast=eh.forecast_ok("2026-12-16", 120.0))
        acks = {"rain-2026-12-16-medium": {"by": "WEATHER-T1", "at": 1}}
        weather = {a["id"]: a for a in project_alerts(alerts, "weather_manager", acks)}
        traffic = {a["id"]: a for a in project_alerts(alerts, "traffic_manager", acks)}
        parking = {a["id"]: a for a in project_alerts(alerts, "parking_manager", {})}
        self.assertFalse(weather["rain-2026-12-16-medium"]["context_only"])
        self.assertTrue(weather["rain-2026-12-16-medium"]["acknowledgement"]["acknowledged"])
        ctx = traffic["rain-2026-12-16-medium"]
        self.assertTrue(ctx["context_only"])                 # context headline only for other domains
        self.assertNotIn("evidence", ctx)
        self.assertIsNone(ctx["acknowledgement"])
        self.assertIn("traffic-data", traffic)
        self.assertNotIn("traffic-data", parking)             # other managers' data notices stay hidden
        self.assertIn("parking-data", parking)
        self.assertNotIn("series-gap", " ".join(traffic))


if __name__ == "__main__":
    unittest.main()
