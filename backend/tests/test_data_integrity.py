"""Rainfall series logic, the extended-series builder, documented-facts drift and data preservation."""

import csv
import hashlib
import importlib.util
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

import helpers
from helpers import PROJECT_ROOT
from app.core import study_area
from app.services import documented_facts as facts
from app.services.rainfall_series import RainfallSeries, load_rainfall_series
from app.services.spatial_facts import get_spatial_facts

BUILD_SCRIPT = PROJECT_ROOT / "backend" / "scripts" / "build_extended_rainfall_series.py"


def load_builder():
    spec = importlib.util.spec_from_file_location("build_extended", BUILD_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RainfallSeriesLogicTests(unittest.TestCase):
    def test_segments_gaps_and_sums(self):
        values = {date(2024, 1, 1) + timedelta(days=i): 1.0 for i in range(10)}
        values.update({date(2024, 1, 20) + timedelta(days=i): 2.0 for i in range(5)})
        s = RainfallSeries(values, "x.csv")
        self.assertEqual(len(s.segments()), 2)
        self.assertEqual(s.gaps(), [(date(2024, 1, 11), date(2024, 1, 19), 9)])
        self.assertEqual(s.data_through, date(2024, 1, 24))
        self.assertEqual(s.sum_between(date(2024, 1, 1), date(2024, 1, 24)), (20.0, 15, 24))   # gap days are not counted as zero
        self.assertEqual(s.count_at_least(2.0), 5)
        info = s.info(date(2024, 2, 3))
        self.assertEqual(info["days_behind_today"], 10)
        self.assertEqual(info["gaps"][0]["missing_days"], 9)

    def test_real_series_loads_and_reports_coverage(self):
        s = load_rainfall_series()
        self.assertIsNotNone(s)
        self.assertGreaterEqual(len(s), 1096)
        self.assertEqual(s.data_from, date(2022, 1, 1))
        self.assertGreaterEqual(s.data_through, date(2024, 12, 31))
        self.assertEqual(s.maximum()[0], date(2024, 8, 31))      # matches the documented 2024-08-31 daily peak date
        self.assertAlmostEqual(s.maximum()[1], 175.2, places=1)

    def test_series_agrees_with_documented_peak_date(self):
        self.assertEqual(load_rainfall_series().maximum()[0].isoformat(), facts.SEPT_2024["peak_daily_rainfall"]["date"])

    def test_prediction_service_reads_the_extended_file_when_present(self):
        from app.services.prediction_service import PredictionService
        ext = PROJECT_ROOT / "data" / "processed" / "weather" / "ajit_singh_nagar_precipitation_daily_extended.csv"
        expected = ext.name if ext.exists() else "ajit_singh_nagar_precipitation_daily.csv"
        self.assertEqual(PredictionService().rainfall_data_path.name, expected)


class ExtendedSeriesBuilderTests(unittest.TestCase):
    def write_csv(self, rows, header=("date", "precipitation_sum_mm")):
        tmp = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="", encoding="utf-8")
        writer = csv.writer(tmp)
        writer.writerow(header)
        writer.writerows(rows)
        tmp.close()
        self.addCleanup(lambda: Path(tmp.name).unlink(missing_ok=True))
        return Path(tmp.name)

    def test_valid_file_with_missing_value_keeps_it_missing(self):
        b = load_builder()
        values, report = b.read_segment(self.write_csv([("2025-01-01", "1.5"), ("2025-01-02", ""), ("2025-01-03", "0")]), "t")
        self.assertEqual(sorted(values), [date(2025, 1, 1), date(2025, 1, 3)])
        self.assertEqual(report["missing_values_in_file"], 1)
        self.assertEqual(report["days_missing_inside_range"], 1)

    def test_rejects_bad_data(self):
        b = load_builder()
        cases = {
            "duplicate": [("2025-01-01", "1"), ("2025-01-01", "2")],
            "negative": [("2025-01-01", "-1")],
            "implausible": [("2025-01-01", "9999")],
            "bad date": [("01/02/2025", "1")],
            "not a number": [("2025-01-01", "abc")],
        }
        for label, rows in cases.items():
            with self.assertRaises(ValueError, msg=label):
                b.read_segment(self.write_csv(rows), "t")

    def test_rejects_missing_columns_and_empty(self):
        b = load_builder()
        with self.assertRaises(ValueError):
            b.read_segment(self.write_csv([("2025-01-01", "1")], header=("day", "mm")), "t")
        with self.assertRaises(ValueError):
            b.read_segment(self.write_csv([]), "t")

    def test_output_never_equals_an_input_file(self):
        b = load_builder()
        self.assertNotIn(b.OUT_CSV, (b.ORIGINAL, b.RECENT))

    def test_shipped_extended_file_is_consistent_with_its_metadata(self):
        import json
        ext = PROJECT_ROOT / "data" / "processed" / "weather" / "ajit_singh_nagar_precipitation_daily_extended.csv"
        meta = PROJECT_ROOT / "data" / "processed" / "weather" / "ajit_singh_nagar_precipitation_daily_extended_metadata.json"
        if not ext.exists():
            self.skipTest("extended series not built")
        m = json.loads(meta.read_text(encoding="utf-8"))
        self.assertEqual(hashlib.sha256(ext.read_bytes()).hexdigest(), m["output_sha256"])
        self.assertEqual(m["validation"]["filled_days"], 0)
        self.assertEqual(m["validation"]["interpolated_values"], 0)
        s = load_rainfall_series()
        self.assertEqual([(g["start"], g["end"]) for g in m["remaining_gaps"]], [(a.isoformat(), b.isoformat()) for a, b, _ in s.gaps()])


class DocumentedFactsDriftTests(unittest.TestCase):
    def test_every_documented_fact_still_appears_in_the_project_sources(self):
        for rel, needle in facts.DRIFT_CHECKS:
            text = (PROJECT_ROOT / rel).read_text(encoding="utf-8")
            self.assertIn(needle, text, f"{needle!r} no longer found in {rel}")


class SpatialFactsTests(unittest.TestCase):
    def setUp(self):
        self.sp = get_spatial_facts()

    def test_flood_service_bbox_matches_study_area_module(self):
        from app.services.flood_service import FloodService
        self.assertEqual({k: round(v, 7) for k, v in FloodService.BBOX.items()}, {k: round(v, 7) for k, v in study_area.BBOX.items()})

    def test_documented_breach_point_is_inside_the_study_area(self):
        b = self.sp.breach_points[0]
        self.assertTrue(study_area.in_bbox(b["latitude"], b["longitude"]))

    def test_hazard_polygons_do_not_overlap_the_study_area(self):
        for layer, info in self.sp.hazard_for_study_area().items():
            self.assertFalse(info["overlaps_study_area"], layer)
            self.assertGreater(info["nearest_m"], 1000, layer)

    def test_september_2024_flood_point_is_inside_the_hazard_layers(self):
        hz = self.sp.hazard_for_point(16.52, 80.62)
        self.assertTrue(all(v["inside"] for v in hz.values()))

    def test_road_summaries_are_consistent(self):
        self.assertEqual(sum(self.sp.road_class_counts().values()), len(self.sp.roads))
        near = self.sp.roads_within(16.539, 80.645, 500)
        self.assertEqual(self.sp.summarize(near)["segments"], len(near))
        self.assertTrue(all(d <= 500 for _, d in near))

    def test_parking_features_counted_from_data(self):
        self.assertEqual(self.sp.parking_feature_count(), 0)

    def test_study_area_geometry(self):
        self.assertTrue(study_area.in_bbox(*[study_area.CENTER["latitude"], study_area.CENTER["longitude"]]))
        self.assertEqual(study_area.distance_to_bbox_m(study_area.CENTER["latitude"], study_area.CENTER["longitude"]), 0.0)
        self.assertGreater(study_area.distance_to_bbox_m(16.525, 80.64), 400)


class DataPreservationTests(unittest.TestCase):
    """Every original data file must be byte-identical to the checksum manifest recorded
    before any change. (New files are allowed; changed or deleted originals are not.)"""

    MANIFEST = PROJECT_ROOT / "docs" / "preservation" / "original_data_manifest.sha256"

    def test_original_data_files_are_unchanged(self):
        if not self.MANIFEST.exists():
            self.skipTest("manifest not present")
        problems = []
        checked = 0
        for line in self.MANIFEST.read_text(encoding="utf-8").splitlines():
            digest, _, rel = line.partition("  ")
            if not rel.startswith("data/"):
                continue
            path = PROJECT_ROOT / rel
            checked += 1
            if not path.exists():
                problems.append(f"missing: {rel}")
            elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                problems.append(f"changed: {rel}")
        self.assertGreater(checked, 100)
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
