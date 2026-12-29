import unittest

import helpers  # noqa: F401
from app.auth import policy
from app.auth.policy import ANY, PUBLIC, ROLE_LIST, authorize, role_allowed

ROLES = ["weather_manager", "flood_manager", "traffic_manager", "parking_manager"]


def allowed_roles(method, path):
    rule = authorize(method, path)
    if rule is None:
        return None
    return [r for r in ROLES if role_allowed(rule, r)]


class PolicyTableTests(unittest.TestCase):
    def test_public_paths(self):
        for method, path in (("GET", "/"), ("GET", "/health"), ("POST", "/api/auth/login")):
            self.assertEqual(authorize(method, path).access, PUBLIC)

    def test_auth_endpoints_need_session_only(self):
        self.assertEqual(authorize("POST", "/api/auth/logout").access, ANY)
        self.assertEqual(authorize("GET", "/api/auth/me").access, ANY)
        self.assertIsNone(authorize("GET", "/api/auth/login"))  # wrong method: denied

    def test_domain_endpoints_are_role_exclusive(self):
        self.assertEqual(allowed_roles("GET", "/api/weather/current"), ["weather_manager"])
        self.assertEqual(allowed_roles("GET", "/api/flood/local/summary"), ["flood_manager"])
        self.assertEqual(allowed_roles("GET", "/api/traffic/overview"), ["traffic_manager"])
        self.assertEqual(allowed_roles("GET", "/api/parking/summary"), ["parking_manager"])

    def test_prediction_serves_weather_and_flood(self):
        self.assertEqual(allowed_roles("GET", "/api/prediction/rainfall/concern"), ["weather_manager", "flood_manager"])

    def test_events_read_all_write_traffic_only(self):
        for method in ("GET", "HEAD"):
            self.assertEqual(allowed_roles(method, "/api/events/"), ROLES)
            self.assertEqual(allowed_roles(method, "/api/events/dasara-2026"), ROLES)
        for method in ("POST", "PUT", "DELETE", "PATCH"):
            self.assertEqual(allowed_roles(method, "/api/events/"), ["traffic_manager"], method)
            self.assertEqual(allowed_roles(method, "/api/events/abc"), ["traffic_manager"], method)

    def test_shared_intelligence_open_to_all_signed_in(self):
        for path in ("/api/scenario/options", "/api/intelligence/signals", "/api/alerts", "/api/osm/roads"):
            self.assertEqual(allowed_roles("GET", path), ROLES, path)

    def test_default_deny_for_unknown_paths(self):
        for path in ("/api/unknown", "/api", "/secret", "/docs", "/openapi.json", "/api/weatherx"):
            self.assertIsNone(authorize("GET", path), path)

    def test_docs_public_only_when_enabled(self):
        self.assertIsNone(authorize("GET", "/docs", enable_docs=False))
        self.assertEqual(authorize("GET", "/docs", enable_docs=True).access, PUBLIC)

    def test_path_tricks_are_denied(self):
        for path in ("/api//weather/current", "/api/weather/../flood/overview", "/api/./weather", "/api\\weather"):
            self.assertIsNone(authorize("GET", path), path)

    def test_trailing_slash_is_equivalent(self):
        self.assertEqual(allowed_roles("GET", "/api/events"), allowed_roles("GET", "/api/events/"))

    def test_prefix_boundaries(self):
        # /api/weatherx must NOT be treated as /api/weather
        self.assertIsNone(authorize("GET", "/api/weatherx"))
        self.assertEqual(allowed_roles("GET", "/api/weather"), ["weather_manager"])

    def test_every_role_maps_to_a_slug(self):
        self.assertEqual(set(policy.ROLE_TO_SLUG), set(ROLES))


if __name__ == "__main__":
    unittest.main()
