import json
import math
import unittest
from datetime import date

import engine_helpers as eh
import helpers  # noqa: F401
from app.core import study_area
from app.services import documented_facts as facts
from app.services.scenario_engine import (DOMAINS, ValidationError, assess, validate_input)


def run(payload, **kw):
    p = eh.providers(**kw)
    return assess(validate_input(payload, p), p)


def dims(result, domain):
    return {d["id"]: d for d in result["domains"][domain]["dimensions"]}


class ValidationTests(unittest.TestCase):
    def fields(self, payload):
        with self.assertRaises(ValidationError) as ctx:
            validate_input(payload, eh.providers())
        return {e["field"] for e in ctx.exception.errors}

    def test_rainfall_must_be_a_sensible_number(self):
        for bad in (0, -5, 400.5, "100", None, True, float("nan"), float("inf")):
            self.assertIn("rainfall_mm_per_day", self.fields({"rainfall_mm_per_day": bad}), repr(bad))

    def test_boundary_values_accepted(self):
        for ok in (0.1, 50, 400):
            validate_input({"rainfall_mm_per_day": ok}, eh.providers())

    def test_payload_must_be_object(self):
        self.assertEqual(self.fields([1, 2]), {"body"})

    def test_bad_date(self):
        self.assertIn("date", self.fields({"rainfall_mm_per_day": 60, "date": "31-12-2026"}))
        self.assertIn("date", self.fields({"rainfall_mm_per_day": 60, "date": "1999-01-01"}))

    def test_hypothetical_event_must_be_inside_study_area(self):
        bad = {"mode": "hypothetical", "event_type": "festival", "latitude": 16.525, "longitude": 80.640}
        self.assertIn("event.location", self.fields({"rainfall_mm_per_day": 60, "event": bad}))
        good = {"mode": "hypothetical", "event_type": "festival", "latitude": 16.539, "longitude": 80.645, "name": "Fair"}
        inp = validate_input({"rainfall_mm_per_day": 60, "event": good}, eh.providers())
        self.assertTrue(inp["event"]["inside_study_area"])

    def test_event_type_and_documented_id_validated(self):
        self.assertIn("event.event_type", self.fields({"rainfall_mm_per_day": 60, "event": {
            "mode": "hypothetical", "event_type": "rave", "latitude": 16.539, "longitude": 80.645}}))
        self.assertIn("event.event_id", self.fields({"rainfall_mm_per_day": 60, "event": {"mode": "documented", "event_id": "nope"}}))
        self.assertIn("event.mode", self.fields({"rainfall_mm_per_day": 60, "event": {"mode": "other"}}))

    def test_closed_roads_validated(self):
        self.assertIn("closed_roads", self.fields({"rainfall_mm_per_day": 60, "closed_roads": ["x"] * 11}))
        self.assertIn("closed_roads", self.fields({"rainfall_mm_per_day": 60, "closed_roads": [5]}))

    def test_unsupported_inputs_are_reported_not_silently_used(self):
        inp = validate_input({"rainfall_mm_per_day": 60, "expected_attendance": 50000, "parking_capacity_change_pct": -20,
                              "mystery": 1}, eh.providers())
        fields = {i["field"]: i["reason"] for i in inp["ignored_inputs"]}
        self.assertEqual(set(fields), {"expected_attendance", "parking_capacity_change_pct", "mystery"})
        self.assertIn("not modelled", fields["expected_attendance"])
        result = assess(inp, eh.providers())
        self.assertTrue(any("expected_attendance" in w for w in result["warnings"]))


class HonestyTests(unittest.TestCase):
    def setUp(self):
        self.result = run({"rainfall_mm_per_day": 120, "date": "2026-12-20",
                           "event": {"mode": "hypothetical", "event_type": "festival", "latitude": 16.539, "longitude": 80.645}})

    def test_not_estimable_items_carry_no_numbers_but_do_carry_reasons(self):
        found = 0
        for name in DOMAINS:
            for d in self.result["domains"][name]["dimensions"]:
                if d["status"] == "not_estimable":
                    found += 1
                    self.assertEqual(d["values"], {}, d["id"])
                    self.assertEqual(d["summary"], "Not estimable.")
                    self.assertTrue(d["reason"] and d["enable_with"], d["id"])
                    self.assertIsNone(d["evidence_type"])
        self.assertGreaterEqual(found, 5)

    def test_traffic_congestion_and_parking_demand_never_estimated(self):
        self.assertEqual(dims(self.result, "traffic")["traffic.congestion"]["status"], "not_estimable")
        self.assertEqual(dims(self.result, "parking")["parking.demand"]["status"], "not_estimable")
        self.assertEqual(dims(self.result, "parking")["parking.access"]["status"], "not_estimable")
        self.assertEqual(dims(self.result, "flood")["flood.depth_extent"]["status"], "not_estimable")

    def test_every_answer_states_its_evidence_type(self):
        for name in DOMAINS:
            for d in self.result["domains"][name]["dimensions"]:
                if d["status"] in ("answered", "analogue_only"):
                    self.assertIn(d["evidence_type"], {"live", "documented", "derived", "rule_based", "model"}, d["id"])
                    self.assertTrue(d["basis"], d["id"])
                else:
                    self.assertIsNone(d["evidence_type"], d["id"])

    def test_no_model_claims(self):
        self.assertNotIn("model", {d["evidence_type"] for n in DOMAINS for d in self.result["domains"][n]["dimensions"]})
        self.assertIn("no trained model", self.result["labels"]["engine"].lower())
        self.assertEqual(self.result["labels"]["explanation"], "Rule-Based – No LLM")

    def test_headlines_are_short_and_domain_complete(self):
        self.assertEqual(set(self.result["domains"]), set(DOMAINS))
        for name in DOMAINS:
            self.assertLessEqual(len(self.result["domains"][name]["headline"]["sentence"]), 160)

    def test_coverage_counts_match_dimensions(self):
        for name in DOMAINS:
            block = self.result["domains"][name]
            self.assertEqual(sum(block["coverage"].values()), len(block["dimensions"]))

    def test_provisional_thresholds_never_become_official_warnings(self):
        self.assertTrue(any("provisional" in w.lower() for w in self.result["warnings"]))
        for ind in self.result["indicators"]:
            self.assertFalse(ind["official_warning"])
            self.assertIsNone(ind["severity"])

    def test_city_total_334_is_never_used_as_a_daily_value(self):
        d = dims(self.result, "weather")["weather.sept2024_comparison"]
        self.assertEqual(d["values"]["documented_peak_daily_mm"], 177.2)
        self.assertEqual(d["values"]["documented_city_event_total_mm"], 334.2)
        self.assertTrue(any("not a daily value" in l for l in d["limitations"]))
        self.assertIn("not a daily value", facts.SEPT_2024["city_event_total"]["kind"])
        self.assertIn("daily", facts.SEPT_2024["peak_daily_rainfall"]["kind"])

    def test_deterministic(self):
        a = run({"rainfall_mm_per_day": 120})
        b = run({"rainfall_mm_per_day": 120})
        a.pop("generated_at"), b.pop("generated_at")
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))

    def test_output_is_strict_json(self):
        json.dumps(self.result, allow_nan=False)


class WeatherRuleTests(unittest.TestCase):
    def level(self, mm):
        return dims(run({"rainfall_mm_per_day": mm, "date": "2026-12-20"}), "weather")["weather.rainfall_indicator"]["values"]["level"]

    def test_indicator_boundaries_match_the_real_prediction_service(self):
        from app.services.prediction_service import PredictionService
        real = PredictionService()
        for mm in (49.9, 50, 99.9, 100, 199.9, 200, 300):
            self.assertEqual(self.level(mm), real.get_flood_concern_indicator(mm)["concern_level"], mm)

    def test_history_counts_use_real_series_values(self):
        series = eh.make_series(peak={date(2023, 7, 1): 120.0, date(2023, 7, 2): 101.0})
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20"}, series=series)
        h = dims(r, "weather")["weather.history_frequency"]
        self.assertEqual(h["values"]["days_at_or_above"], 3)  # 120, 101 and the 175.2 mm peak in the stub series
        self.assertEqual(h["values"]["days_in_series"], len(series))
        self.assertEqual(h["values"]["series_max_mm"], 175.2)

    def test_above_series_maximum_is_stated_plainly(self):
        h = dims(run({"rainfall_mm_per_day": 300, "date": "2026-12-20"}), "weather")["weather.history_frequency"]
        self.assertEqual(h["values"]["days_at_or_above"], 0)
        self.assertIn("No day in the series", h["summary"])

    def test_no_series_means_not_estimable_not_a_guess(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20"}, series=None)
        self.assertEqual(dims(r, "weather")["weather.history_frequency"]["status"], "not_estimable")
        self.assertIsNone(r["baseline"]["rainfall"])
        self.assertEqual(r["comparison"][0]["baseline"], "Not estimable")
        self.assertIsNone(r["data_through"])

    def test_stale_series_and_gaps_are_reported_never_filled(self):
        series = eh.make_series(end=date(2025, 3, 31), skip=[(date(2023, 1, 1), date(2023, 1, 10))])
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20"}, series=series)
        text = " ".join(r["warnings"])
        self.assertIn("ends 2025-03-31", text)
        self.assertIn("gap of 10 days", text)
        self.assertEqual(len(series), (date(2025, 3, 31) - date(2022, 1, 1)).days + 1 - 10)

    def test_forecast_only_inside_horizon(self):
        far = dims(run({"rainfall_mm_per_day": 100, "date": "2027-03-01"}), "weather")["weather.forecast_context"]
        self.assertEqual(far["status"], "not_applicable")
        ok = dims(run({"rainfall_mm_per_day": 100, "date": "2026-12-15"}, forecast=eh.forecast_ok("2026-12-15", 33.3)),
                  "weather")["weather.forecast_context"]
        self.assertEqual((ok["status"], ok["evidence_type"], ok["values"]["forecast_mm"]), ("answered", "live", 33.3))
        down = dims(run({"rainfall_mm_per_day": 100, "date": "2026-12-15"}, forecast=eh.FORECAST_DOWN), "weather")["weather.forecast_context"]
        self.assertEqual(down["status"], "error")
        self.assertIn("unreachable", down["reason"].lower())

    def test_forecast_failure_does_not_break_other_questions(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-15"}, forecast=eh.FORECAST_DOWN)
        self.assertEqual(dims(r, "weather")["weather.rainfall_indicator"]["status"], "answered")
        self.assertEqual(dims(r, "flood")["flood.concern_level"]["status"], "answered")

    def test_a_crashing_domain_is_isolated(self):
        p = eh.providers()
        p.forecast = lambda: (_ for _ in ()).throw(RuntimeError("boom"))
        r = assess(validate_input({"rainfall_mm_per_day": 100, "date": "2026-12-15"}, p), p)
        weather = r["domains"]["weather"]["dimensions"]
        self.assertEqual([d["id"] for d in weather], ["weather.engine_error"])
        self.assertEqual(weather[0]["status"], "error")
        self.assertEqual(r["domains"]["flood"]["dimensions"][0]["status"], "answered")


class SpatialTests(unittest.TestCase):
    HYP = {"mode": "hypothetical", "event_type": "festival", "latitude": 16.539, "longitude": 80.645, "name": "Fair"}

    def test_hazard_polygons_do_not_cover_the_study_area_and_the_engine_says_so(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20"})
        flood = dims(r, "flood")["flood.hazard_proximity"]
        layers = flood["values"]["layers"]
        for layer in layers.values():
            self.assertFalse(layer["overlaps_study_area"])
            self.assertGreater(layer["nearest_m"], 1000)
        self.assertIn("No mapped hazard polygon overlaps the study area", flood["summary"])
        self.assertTrue(any("does not mean the area is safe" in l for l in flood["limitations"]))
        self.assertIn("2024 breach point", flood["summary"])

    def test_event_inside_gets_road_proximity_and_map_features(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20", "event": self.HYP})
        near = dims(r, "traffic")["traffic.roads_near_event"]
        self.assertEqual(near["status"], "answered")
        self.assertEqual(near["evidence_type"], "derived")
        s250, s500 = near["values"]["within_250m"], near["values"]["within_500m"]
        self.assertLessEqual(s250["segments"], s500["segments"])
        self.assertIn("Proximity", " ".join(near["limitations"]))
        layers = {f["properties"]["layer"] for f in r["spatial"]["features"]}
        self.assertTrue({"event_location", "breach_point", "roads_near_event", "nearest_hazard_link"} <= layers)

    def test_event_outside_is_context_only(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20", "event": {"mode": "documented", "event_id": "ev-outside"}})
        self.assertEqual(dims(r, "traffic")["traffic.roads_near_event"]["status"], "not_applicable")
        self.assertTrue(any("outside the study-area boundary" in w for w in r["warnings"]))
        ev = r["scenario"]["event"]
        self.assertFalse(ev["inside_study_area"])
        self.assertGreater(ev["distance_outside_m"], 300)
        self.assertAlmostEqual(ev["distance_outside_m"], round(study_area.distance_to_bbox_m(16.525, 80.640)), delta=1)

    def test_documented_event_roads_are_text_only(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20", "event": {"mode": "documented", "event_id": "ev-inside"}})
        d = dims(r, "traffic")["traffic.documented_affected_roads"]
        self.assertEqual((d["status"], d["evidence_type"]), ("answered", "documented"))
        self.assertIn("Test Road", d["summary"])

    def test_closure_assumption_is_arithmetic_on_real_geometry(self):
        from app.services.spatial_facts import get_spatial_facts
        sp = get_spatial_facts()
        name = sp.named_roads()[0]["name"]
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20", "closed_roads": [name, "No Such Road"]})
        c = dims(r, "traffic")["traffic.closure_assumption"]
        self.assertEqual(c["status"], "answered")
        expected = sum(x.length_m for x in sp.roads if x.name and x.name.lower() == name.lower()) / 1000
        self.assertAlmostEqual(c["values"]["removed_length_km"], expected, places=2)
        self.assertEqual(c["values"]["unmatched"], ["No Such Road"])
        self.assertAlmostEqual(c["values"]["share_of_network_pct"], 100 * expected / (sp.total_length_m / 1000), delta=0.01)
        self.assertIn("Not a traffic model", c["basis"])
        row = next(x for x in r["comparison"] if x["metric"] == "Mapped road network (km)")
        self.assertTrue(row["change"].startswith("-"))
        self.assertTrue(any("no such road" in w.lower() for w in r["warnings"]))
        self.assertTrue(any(f"Only {len(sp.named_roads())} distinct road names" in w for w in r["warnings"]))

    def test_closure_with_no_matching_names_is_not_estimable(self):
        r = run({"rainfall_mm_per_day": 100, "date": "2026-12-20", "closed_roads": ["Nonexistent Road"]})
        self.assertEqual(dims(r, "traffic")["traffic.closure_assumption"]["status"], "not_estimable")


if __name__ == "__main__":
    unittest.main()
