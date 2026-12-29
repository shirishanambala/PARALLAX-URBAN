"""HTTP-level tests against the real application (main.py): login, cookies, CSRF, the full
role matrix, the new endpoints, and regression of the existing API.

These tests never contact Open-Meteo/APSDMA (the forecast provider is replaced by a stub),
never write to data/ and use a throw-away SQLite database.
"""

import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers
from helpers import PROJECT_ROOT, ROLE_BY_SLUG
import engine_helpers as eh

_TMP = tempfile.mkdtemp(prefix="pu_http_")
_DB = Path(_TMP) / "http.db"
os.environ["PARALLAX_DB_PATH"] = str(_DB)
os.environ["PARALLAX_AUTH_ENFORCED"] = "true"
os.environ["PARALLAX_WEATHER_CACHE_SECONDS"] = "0"

from starlette.testclient import TestClient  # noqa: E402
from app.auth.runtime import get_auth_service, reset_auth_service_cache  # noqa: E402
from app.auth.policy import authorize, role_allowed  # noqa: E402
import regression_utils  # noqa: E402

ROLES = list(ROLE_BY_SLUG.values())
LOGIN_HEADERS = {"X-Requested-With": "pytest"}


def setUpModule():
    os.environ["PARALLAX_DB_PATH"] = str(_DB)
    reset_auth_service_cache()


def tearDownModule():
    reset_auth_service_cache()
    shutil.rmtree(_TMP, ignore_errors=True)


class AppCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["PARALLAX_DB_PATH"] = str(_DB)
        os.environ["PARALLAX_AUTH_ENFORCED"] = "true"
        reset_auth_service_cache()
        import main
        cls.main = main
        cls.service = get_auth_service()
        if not cls.service.list_managers():
            cls.creds = helpers.make_managers(cls.service)
            AppCase._creds = cls.creds
        cls.creds = AppCase._creds
        from app.services import adapters
        cls._patch = mock.patch.object(adapters, "_forecast", new=lambda: eh.forecast_ok("2026-12-16", 120.0))
        cls._patch.start()

    @classmethod
    def tearDownClass(cls):
        cls._patch.stop()

    def client(self):
        return TestClient(self.main.app)

    def login(self, slug, client=None, password=None):
        client = client or self.client()
        mid, pw = self.creds[slug]
        r = client.post("/api/auth/login", json={"manager_id": mid, "password": password or pw, "manager": slug}, headers=LOGIN_HEADERS)
        return client, r

    def authed(self, slug):
        client, r = self.login(slug)
        self.assertEqual(r.status_code, 200, r.text)
        return client, {"X-CSRF-Token": r.json()["csrf_token"]}


class AuthFlowTests(AppCase):
    def test_login_sets_secure_cookie_and_returns_profile(self):
        client, r = self.login("flood")
        self.assertEqual(r.status_code, 200)
        body = r.json()
        self.assertEqual((body["manager"]["role"], body["manager"]["manager"]), ("flood_manager", "flood"))
        self.assertTrue(body["csrf_token"])
        cookie = r.headers["set-cookie"].lower()
        for flag in ("httponly", "samesite=lax", "path=/"):
            self.assertIn(flag, cookie)
        self.assertNotIn(self.creds["flood"][1], r.text)
        self.assertNotIn("password", body)

    def test_login_requires_custom_header(self):
        r = self.client().post("/api/auth/login", json={"manager_id": "x", "password": "y", "manager": "flood"})
        self.assertEqual((r.status_code, r.json()["code"]), (403, "csrf_failed"))

    def test_bad_credentials_and_wrong_workspace_look_identical(self):
        _, wrong_pw = self.login("traffic", password="Not-The-Password-1")
        mid, pw = self.creds["traffic"]
        r = self.client().post("/api/auth/login", json={"manager_id": mid, "password": pw, "manager": "parking"}, headers=LOGIN_HEADERS)
        self.assertEqual(wrong_pw.status_code, 401)
        self.assertEqual(r.status_code, 401)
        self.assertEqual(wrong_pw.json(), r.json())

    def test_malformed_logins(self):
        c = self.client()
        for body in ({}, {"manager_id": "a"}, {"manager_id": "a", "password": "b", "manager": "admin"},
                     {"manager_id": 5, "password": "b", "manager": "flood"}, {"manager_id": "a" * 100, "password": "b", "manager": "flood"}):
            self.assertEqual(c.post("/api/auth/login", json=body, headers=LOGIN_HEADERS).status_code, 400, body)
        self.assertEqual(c.post("/api/auth/login", content=b"not json", headers=LOGIN_HEADERS).status_code, 400)

    def test_session_me_logout_cycle(self):
        client, hdr = self.authed("weather")
        me = client.get("/api/auth/me")
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.json()["manager"]["manager_id"], self.creds["weather"][0])
        self.assertEqual(client.post("/api/auth/logout").status_code, 403)          # CSRF required
        self.assertEqual(client.post("/api/auth/logout", headers=hdr).status_code, 200)
        self.assertEqual(client.get("/api/auth/me").status_code, 401)               # server-side revoked
        self.assertEqual(client.get("/api/prediction/models").status_code, 401)

    def test_tampered_or_stolen_cookie_is_rejected(self):
        c = self.client()
        c.cookies.set("pu_session", "A" * 43)
        self.assertEqual(c.get("/api/auth/me").status_code, 401)

    def test_relogin_replaces_previous_session(self):
        client, _ = self.login("parking")
        old = client.cookies.get("pu_session")
        client2 = self.client()
        client2.cookies.set("pu_session", old)
        _, r = self.login("parking", client=client2)
        self.assertEqual(r.status_code, 200)
        self.assertNotEqual(r.cookies.get("pu_session"), old)
        stale = self.client()
        stale.cookies.set("pu_session", old)
        self.assertEqual(stale.get("/api/auth/me").status_code, 401)

    def test_lockout_over_http(self):
        sid = self.service
        sid.create_manager("LOCK-TEST", "parking_manager", "Lock", "Tr1cky-Phrase-Zq9x")
        c = self.client()
        statuses = []
        for i in range(7):
            statuses.append(c.post("/api/auth/login", json={"manager_id": "LOCK-TEST", "password": "wrong-wrong-1", "manager": "parking"},
                                   headers=LOGIN_HEADERS).status_code)
        self.assertEqual(statuses[:5], [401] * 5)
        self.assertEqual(statuses[5], 429)
        good = c.post("/api/auth/login", json={"manager_id": "LOCK-TEST", "password": "Tr1cky-Phrase-Zq9x", "manager": "parking"}, headers=LOGIN_HEADERS)
        self.assertEqual(good.status_code, 429)
        self.assertIn("Retry-After", good.headers)

    def test_security_headers(self):
        client, _ = self.authed("traffic")
        r = client.get("/api/auth/me")
        self.assertEqual(r.headers["x-content-type-options"], "nosniff")
        self.assertEqual(r.headers["x-frame-options"], "DENY")
        self.assertEqual(r.headers["cache-control"], "no-store")
        self.assertEqual(self.client().get("/health").headers["referrer-policy"], "no-referrer")

    def test_api_docs_are_not_exposed(self):
        anon = self.client()
        for path in ("/docs", "/openapi.json", "/redoc"):
            self.assertIn(anon.get(path).status_code, (401, 403, 404), path)
        client, _ = self.authed("flood")
        for path in ("/docs", "/openapi.json"):
            self.assertIn(client.get(path).status_code, (403, 404), path)

    def test_unauthenticated_requests_to_api_are_refused(self):
        anon = self.client()
        for path in ("/api/weather/current", "/api/flood/overview", "/api/traffic/overview", "/api/parking/overview",
                     "/api/events/", "/api/osm/roads", "/api/prediction/models", "/api/scenario/options", "/api/alerts"):
            r = anon.get(path)
            self.assertEqual((path, r.status_code), (path, 401))
        self.assertEqual(anon.get("/health").status_code, 200)
        self.assertEqual(anon.get("/").status_code, 200)


# (method, path, roles allowed, json body). Probes are chosen so permitted calls fail validation or are file-based,
# so the matrix never triggers a live weather request or modifies data.
PROBES = [
    ("GET", "/api/weather/historical", {"weather_manager"}, None),
    ("GET", "/api/flood/rainfall/historical", {"flood_manager"}, None),
    ("GET", "/api/flood/local/summary", {"flood_manager"}, None),
    ("GET", "/api/flood/evidence", {"flood_manager"}, None),
    ("GET", "/api/traffic/live-status", {"traffic_manager"}, None),
    ("GET", "/api/parking/summary", {"parking_manager"}, None),
    ("GET", "/api/prediction/models", {"weather_manager", "flood_manager"}, None),
    ("GET", "/api/prediction/rainfall/series", {"weather_manager", "flood_manager"}, None),
    ("GET", "/api/osm/summary", set(ROLES), None),
    ("GET", "/api/events/", set(ROLES), None),
    ("GET", "/api/events/overview", set(ROLES), None),
    ("POST", "/api/events/", {"traffic_manager"}, {}),                 # invalid body: no event is created
    ("DELETE", "/api/events/does-not-exist", {"traffic_manager"}, None),
    ("GET", "/api/scenario/options", set(ROLES), None),
    ("GET", "/api/intelligence/signals", set(ROLES), None),
    ("GET", "/api/intelligence/readiness", set(ROLES), None),
    ("GET", "/api/intelligence/study-area", set(ROLES), None),
    ("GET", "/api/alerts", set(ROLES), None),
    ("GET", "/api/not-a-real-route", set(), None),
]


class RoleMatrixTests(AppCase):
    def test_every_probe_for_every_role(self):
        failures = []
        for slug, role in ROLE_BY_SLUG.items():
            client, hdr = self.authed(slug)
            for method, path, allowed, body in PROBES:
                kwargs = {"headers": hdr}
                if body is not None:
                    kwargs["json"] = body
                r = client.request(method, path, **kwargs)
                if role in allowed and r.status_code in (401, 403):
                    failures.append(f"{role} should reach {method} {path} but got {r.status_code}")
                if role not in allowed and r.status_code != 403:
                    failures.append(f"{role} should be forbidden {method} {path} but got {r.status_code}")
        self.assertEqual(failures, [])

    def test_unsafe_methods_need_csrf_token(self):
        client, hdr = self.authed("traffic")
        self.assertEqual(client.post("/api/events/", json={}).status_code, 403)
        self.assertEqual(client.post("/api/events/", json={}, headers={"X-CSRF-Token": "wrong"}).status_code, 403)
        self.assertNotEqual(client.post("/api/events/", json={}, headers=hdr).status_code, 403)
        self.assertEqual(client.post("/api/scenario/assess", json={"rainfall_mm_per_day": 60}).status_code, 403)

    def test_csrf_token_is_bound_to_the_session(self):
        _, hdr_a = self.authed("traffic")
        client_b, hdr_b = self.authed("traffic")
        self.assertNotEqual(hdr_a["X-CSRF-Token"], hdr_b["X-CSRF-Token"])
        self.assertEqual(client_b.post("/api/events/", json={}, headers=hdr_a).status_code, 403)

    def test_only_traffic_manager_may_change_events(self):
        for slug in ("weather", "flood", "parking"):
            client, hdr = self.authed(slug)
            self.assertEqual(client.post("/api/events/", json={}, headers=hdr).status_code, 403, slug)
            self.assertEqual(client.put("/api/events/x", json={}, headers=hdr).status_code, 403, slug)
            self.assertEqual(client.delete("/api/events/x", headers=hdr).status_code, 403, slug)
            self.assertEqual(client.get("/api/events/").status_code, 200, slug)
        client, hdr = self.authed("traffic")
        # The original route answers a missing id with a client error (400); the point is it is not blocked by auth.
        self.assertIn(client.delete("/api/events/does-not-exist", headers=hdr).status_code, (400, 404))

    def test_events_file_untouched_by_the_matrix(self):
        path = PROJECT_ROOT / "data" / "processed" / "events" / "events.json"
        manifest = {l.split("  ")[1]: l.split("  ")[0] for l in (PROJECT_ROOT / "docs/preservation/original_data_manifest.sha256").read_text().splitlines()}
        import hashlib
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), manifest["data/processed/events/events.json"])

    def test_enforcement_can_be_switched_off_for_legacy_use(self):
        with mock.patch.dict(os.environ, {"PARALLAX_AUTH_ENFORCED": "false"}):
            self.assertEqual(self.client().get("/api/flood/overview").status_code, 200)
        self.assertEqual(self.client().get("/api/flood/overview").status_code, 401)


class SharedIntelligenceHttpTests(AppCase):
    HYP = {"mode": "hypothetical", "event_type": "festival", "latitude": 16.539, "longitude": 80.645, "name": "Test fair"}

    def assess(self, slug, **extra):
        client, hdr = self.authed(slug)
        body = {"rainfall_mm_per_day": 120, "date": "2024-09-01", "event": self.HYP}
        body.update(extra)
        return client.post("/api/scenario/assess", json=body, headers=hdr)

    def test_each_manager_gets_a_different_projection_of_the_same_scenario(self):
        results = {}
        for slug, role in ROLE_BY_SLUG.items():
            r = self.assess(slug)
            self.assertEqual(r.status_code, 200, r.text)
            results[slug] = r.json()
            self.assertEqual(results[slug]["viewer"], {"role": role, "domain": slug})
        for slug, data in results.items():
            for name, block in data["domains"].items():
                self.assertEqual("dimensions" in block, name == slug, f"{slug} sees {name}")
            self.assertEqual(set(data["explanation"]), {slug})
            self.assertEqual(data["labels"]["explanation"], "Rule-Based – No LLM")
        self.assertIn("traffic.roads_near_event", {d["id"] for d in results["traffic"]["domains"]["traffic"]["dimensions"]})
        self.assertIn("flood.hazard_proximity", {d["id"] for d in results["flood"]["domains"]["flood"]["dimensions"]})
        headlines = {slug: data["domains"][slug]["headline"]["sentence"] for slug, data in results.items()}
        self.assertEqual(len(set(headlines.values())), 4)

    def test_role_cannot_be_chosen_in_the_request(self):
        r = self.assess("traffic", role="flood_manager", manager="flood")
        self.assertEqual(r.json()["viewer"]["role"], "traffic_manager")
        self.assertEqual({i["field"] for i in r.json()["scenario"]["ignored_inputs"]}, {"role", "manager"})

    def test_validation_errors(self):
        client, hdr = self.authed("flood")
        r = client.post("/api/scenario/assess", json={"rainfall_mm_per_day": -1, "event": {"mode": "hypothetical", "event_type": "festival", "latitude": 1, "longitude": 1}}, headers=hdr)
        self.assertEqual(r.status_code, 422)
        self.assertEqual({e["field"] for e in r.json()["errors"]}, {"rainfall_mm_per_day", "event.location"})
        self.assertEqual(client.post("/api/scenario/assess", content=b"nope", headers=hdr).status_code, 400)

    def test_rate_limit(self):
        client, hdr = self.authed("parking")
        limiter = self.service.scenario_limiter
        limiter._events.clear()
        old = limiter.limit
        limiter.limit = 3
        try:
            codes = [client.post("/api/scenario/assess", json={"rainfall_mm_per_day": 60, "date": "2024-09-01"}, headers=hdr).status_code for _ in range(5)]
        finally:
            limiter.limit = old
            limiter._events.clear()
        self.assertEqual(codes[:3], [200] * 3)
        self.assertEqual(codes[3:], [429, 429])

    def test_options_are_honest(self):
        client, _ = self.authed("traffic")
        o = client.get("/api/scenario/options").json()
        values = [p["value"] for p in o["rainfall"]["presets"]]
        self.assertIn(50.0, values), self.assertIn(100.0, values), self.assertIn(200.0, values)
        self.assertNotIn(334.2, values)                       # city event total is not a daily value
        self.assertTrue(o["rainfall"]["thresholds_provisional"])
        self.assertEqual({u["field"] for u in o["unsupported_parameters"]}, {"event_size", "parking_capacity_change"})
        self.assertGreaterEqual(len(o["named_roads"]), 10)
        inside = [e["id"] for e in o["documented_events"] if e["inside_study_area"]]
        outside = [e for e in o["documented_events"] if not e["inside_study_area"]]
        self.assertTrue(inside and outside)
        self.assertTrue(all(e["distance_outside_m"] > 0 for e in outside))
        self.assertEqual(o["study_area"]["bbox"]["min_lat"], 16.5294512)

    def test_documented_events_can_be_used_and_outside_events_are_context_only(self):
        client, hdr = self.authed("traffic")
        opts = client.get("/api/scenario/options").json()
        outside = next(e for e in opts["documented_events"] if not e["inside_study_area"])
        r = client.post("/api/scenario/assess", json={"rainfall_mm_per_day": 80, "date": "2024-09-01",
                                                      "event": {"mode": "documented", "event_id": outside["id"]}}, headers=hdr)
        self.assertEqual(r.status_code, 200)
        self.assertTrue(any("outside the study-area boundary" in w for w in r.json()["warnings"]))

    def test_signals_and_readiness_projection(self):
        for slug in ROLE_BY_SLUG:
            client, _ = self.authed(slug)
            signals = client.get("/api/intelligence/signals").json()["signals"]
            for s in signals:
                self.assertEqual(s["detail"] is not None, s["domain"] in (slug, "events", "gis"), (slug, s["id"]))
            matrix = client.get("/api/intelligence/readiness").json()
            for row in matrix["rows"]:
                self.assertEqual("detail" in next(iter(row["cells"].values())), row["detail_visible"])
            self.assertEqual([r["module"] for r in matrix["rows"] if r["is_own"]], [slug])
            study = client.get("/api/intelligence/study-area").json()
            self.assertEqual(study["count"], 1)

    def test_alerts_projection_and_acknowledgement(self):
        weather, w_hdr = self.authed("weather")
        flood, f_hdr = self.authed("flood")
        traffic, t_hdr = self.authed("traffic")
        alert_id = "rain-2026-12-16-medium"
        w_alerts = {a["id"]: a for a in weather.get("/api/alerts").json()["alerts"]}
        t_alerts = {a["id"]: a for a in traffic.get("/api/alerts").json()["alerts"]}
        self.assertFalse(w_alerts[alert_id]["acknowledgement"]["acknowledged"])
        self.assertTrue(t_alerts[alert_id]["context_only"])
        self.assertIsNone(t_alerts[alert_id]["severity"])
        self.assertEqual(traffic.post(f"/api/alerts/{alert_id}/acknowledge", headers=t_hdr).status_code, 404)  # not their alert
        self.assertEqual(weather.post(f"/api/alerts/{alert_id}/acknowledge").status_code, 403)                    # CSRF
        ack = weather.post(f"/api/alerts/{alert_id}/acknowledge", headers=w_hdr)
        self.assertEqual(ack.status_code, 200)
        self.assertEqual(ack.json()["acknowledgement"]["by"], self.creds["weather"][0])
        self.assertTrue({a["id"]: a for a in weather.get("/api/alerts").json()["alerts"]}[alert_id]["acknowledgement"]["acknowledged"])
        self.assertFalse({a["id"]: a for a in flood.get("/api/alerts").json()["alerts"]}[alert_id]["acknowledgement"]["acknowledged"])
        self.assertEqual(weather.post("/api/alerts/not-an-alert/acknowledge", headers=w_hdr).status_code, 404)
        self.assertTrue(weather.get("/api/alerts").json()["thresholds_provisional"])

    def test_rainfall_series_endpoint(self):
        client, _ = self.authed("weather")
        r = client.get("/api/prediction/rainfall/series?start=2024-08-30&end=2024-09-01").json()
        self.assertEqual([d["date"] for d in r["daily"]], ["2024-08-30", "2024-08-31", "2024-09-01"])
        self.assertEqual(max(d["mm"] for d in r["daily"]), 175.2)
        self.assertIn("gaps", r["info"])
        self.assertEqual(client.get("/api/prediction/rainfall/series?start=bad").status_code, 422)
        traffic, _ = self.authed("traffic")
        self.assertEqual(traffic.get("/api/prediction/rainfall/series").status_code, 403)


class ExistingApiRegressionTests(AppCase):
    """The existing endpoints must still behave exactly as the original backend did."""

    def test_existing_endpoints_match_the_recorded_original_behaviour(self):
        baseline = json.loads((Path(__file__).parent / "fixtures" / "existing_api_baseline.json").read_text(encoding="utf-8"))["endpoints"]
        clients = {role: self.authed(slug)[0] for slug, role in ROLE_BY_SLUG.items()}
        anon = self.client()
        differences = []
        for url, expected in baseline.items():
            path = url.split("?")[0]
            rule = authorize("GET", path)
            if rule.access == "public":
                client = anon
            else:
                role = next(r for r in ROLES if role_allowed(rule, r))
                client = clients[role]
            response = client.get(url)
            keys, digest = regression_utils.normalize_and_hash(url, response.json(), str(PROJECT_ROOT))
            if (response.status_code, keys, digest) != (expected["status"], expected["top_level_keys"], expected["normalized_body_sha256"]):
                differences.append((url, response.status_code))
        self.assertEqual(len(baseline), 35)
        self.assertEqual(differences, [])

    def test_prediction_for_the_original_last_day_is_identical_with_the_extended_series(self):
        client, _ = self.authed("weather")
        r = client.get("/api/prediction/rainfall/persistence?date=2024-12-31").json()
        self.assertTrue(r["success"])
        prev = client.get("/api/prediction/rainfall/series?start=2024-12-30&end=2024-12-30").json()["daily"][0]["mm"]
        self.assertEqual(r["prediction"]["predicted_rainfall_mm"], prev) if "prediction" in r else None

    def test_prediction_default_date_now_follows_the_extended_series(self):
        client, _ = self.authed("weather")
        info = client.get("/api/prediction/rainfall/series").json()["info"]
        models = client.get("/api/prediction/models").json()
        self.assertEqual(models["data_used"]["total_days"], info["days_present"])


if __name__ == "__main__":
    unittest.main()
