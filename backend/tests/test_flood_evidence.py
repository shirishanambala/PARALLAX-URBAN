"""Historical flood evidence register (Part 8) and the safe download script."""

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

import helpers
from helpers import PROJECT_ROOT

REGISTER = PROJECT_ROOT / "data" / "processed" / "flood" / "evidence" / "flood_evidence_register.json"
SCRIPT = PROJECT_ROOT / "backend" / "scripts" / "fetch_flood_evidence.py"
ALLOWED_STATUS = {"catalogued_not_downloaded", "integrated", "not_available_manual_only", "downloaded_not_georeferenced", "georeferenced"}


def load_script():
    spec = importlib.util.spec_from_file_location("fetch_flood_evidence", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RegisterTests(unittest.TestCase):
    def setUp(self):
        self.reg = json.loads(REGISTER.read_text(encoding="utf-8"))

    def test_every_source_has_the_required_honesty_fields(self):
        required = {"id", "title", "publisher", "evidence_class", "evidence_scope", "observation_note", "publication_note",
                    "status", "georeferenced", "can_show", "cannot_show", "blockers"}
        ids = set()
        for s in self.reg["sources"]:
            self.assertLessEqual(required, set(s), s.get("id"))
            self.assertIn(s["status"], ALLOWED_STATUS, s["id"])
            self.assertNotIn(s["id"], ids)
            ids.add(s["id"])

    def test_nothing_is_claimed_georeferenced_or_downloaded_without_a_file(self):
        for s in self.reg["sources"]:
            if s["georeferenced"] or s["status"] in ("downloaded_not_georeferenced", "georeferenced"):
                self.assertTrue(s["local_file"], f"{s['id']} claims a file but lists none")
                self.assertTrue((PROJECT_ROOT / s["local_file"]).exists(), s["local_file"])
        self.assertFalse(self.reg["georeferencing"]["performed"])

    def test_street_level_data_is_declared_unavailable(self):
        self.assertIn("Not available", self.reg["honesty_summary"]["street_level_observations"])
        for s in self.reg["sources"]:
            self.assertNotIn("street_level", s["evidence_scope"])
            if s["evidence_class"] == "satellite_inundation_map":
                self.assertTrue(any("Depth" in c or "depth" in c for c in s["cannot_show"]), s["id"])

    def test_satellite_maps_state_the_date_they_depict(self):
        maps = [s for s in self.reg["sources"] if s["evidence_class"] == "satellite_inundation_map"]
        self.assertGreaterEqual(len(maps), 3)
        self.assertEqual({m["observation_date"] for m in maps}, {"2024-09-01", "2024-09-06", "2024-09-11"})
        self.assertIn("after the documented 2024-08-31 rainfall peak", json.dumps(maps))

    def test_publication_dates_are_never_assumed(self):
        for s in self.reg["sources"]:
            self.assertIsNone(s["publication_date"], s["id"])
        zenodo = next(s for s in self.reg["sources"] if s["id"] == "zenodo-hec-ras-budameru")
        self.assertIn("not evidence of a 2025 flood", zenodo["publication_note"])

    def test_modelled_depths_are_never_stored_as_data(self):
        blob = json.dumps(self.reg)
        self.assertIn("neither is shown as flood depth", blob)
        for s in self.reg["sources"]:
            self.assertNotIn("depth_m", s)
        self.assertNotIn("breach_date_documented", blob)   # an earlier unverified date must not return


class DownloadScriptTests(unittest.TestCase):
    def setUp(self):
        self.mod = load_script()
        self.tmp = Path(tempfile.mkdtemp(prefix="pu_dl_"))
        self.addCleanup(lambda: __import__("shutil").rmtree(self.tmp, ignore_errors=True))

    def src(self, name, content: bytes) -> str:
        p = self.tmp / name
        p.write_bytes(content)
        return p.as_uri()

    def test_downloads_a_pdf_and_records_its_checksum(self):
        data = b"%PDF-1.7 fake map bytes"
        rec = self.mod.download("map-a", self.src("a.pdf", data), self.tmp / "out")
        self.assertEqual(rec["result"], "downloaded")
        self.assertEqual(rec["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual((self.tmp / "out" / "map-a.pdf").read_bytes(), data)

    def test_never_overwrites_an_existing_file(self):
        self.mod.download("map-b", self.src("b.pdf", b"%PDF original"), self.tmp / "out")
        rec = self.mod.download("map-b", self.src("b2.pdf", b"%PDF replacement"), self.tmp / "out")
        self.assertEqual(rec["result"], "skipped_exists")
        self.assertEqual((self.tmp / "out" / "map-b.pdf").read_bytes(), b"%PDF original")

    def test_rejects_non_pdf_content(self):
        rec = self.mod.download("map-c", self.src("c.html", b"<html>login page</html>"), self.tmp / "out")
        self.assertEqual(rec["result"], "rejected_not_pdf")
        self.assertFalse((self.tmp / "out" / "map-c.pdf").exists())

    def test_failures_are_recorded_not_raised(self):
        rec = self.mod.download("map-d", (self.tmp / "missing.pdf").as_uri(), self.tmp / "out")
        self.assertEqual(rec["result"], "failed")
        self.assertIn("error", rec)

    def test_script_only_writes_inside_the_new_evidence_folder(self):
        self.assertEqual(self.mod.RAW_DIR, PROJECT_ROOT / "data" / "raw" / "flood" / "evidence")


if __name__ == "__main__":
    unittest.main()
