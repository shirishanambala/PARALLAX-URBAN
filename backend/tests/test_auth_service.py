import sqlite3
import unittest

import helpers
from helpers import Clock, TempDbCase, make_managers, test_settings
from app.auth.service import AuthError, AuthService, RateLimiter
from app.core import database


class AuthServiceTests(TempDbCase):
    def setUp(self):
        self.clock = Clock()
        # A fresh database per test keeps lockout state isolated.
        self.db = self.db_path.with_name(f"{self._testMethodName}.db")
        self.settings = test_settings(self.db)
        self.svc = AuthService(self.db, self.settings, clock=self.clock)
        self.creds = make_managers(self.svc)

    def login(self, slug="traffic", password=None, role=None, ip="10.0.0.1"):
        mid, pw = self.creds[slug]
        return self.svc.authenticate(mid, password or pw, role or helpers.ROLE_BY_SLUG[slug], ip)

    # ---- accounts
    def test_create_manager_validation(self):
        with self.assertRaises(ValueError):
            self.svc.create_manager("x", "flood_manager", "X", "Sup3r-Secret-Pass")        # bad id
        with self.assertRaises(ValueError):
            self.svc.create_manager("FLOOD-09", "flood_manager", "X", "short")            # weak password
        with self.assertRaises(ValueError):
            self.svc.create_manager("FLOOD-09", "not_a_role", "X", "Sup3r-Secret-Pass")   # bad role
        with self.assertRaises(ValueError):
            self.svc.create_manager("flood-t1", "flood_manager", "dup", "Sup3r-Secret-Pass")  # duplicate (case-insensitive)

    def test_no_plaintext_password_in_database(self):
        raw = self.db.read_bytes()
        for _, (_, pw) in self.creds.items():
            self.assertNotIn(pw.encode(), raw)
        with database.db(self.db) as conn:
            for row in conn.execute("SELECT password_hash FROM managers"):
                self.assertTrue(row["password_hash"].startswith("scrypt$"))

    # ---- login
    def test_successful_login_and_case_insensitive_id(self):
        m = self.svc.authenticate(self.creds["flood"][0].lower(), self.creds["flood"][1], "flood_manager", "1.1.1.1")
        self.assertEqual(m.role, "flood_manager")

    def test_wrong_password_and_unknown_id_are_indistinguishable(self):
        with self.assertRaises(AuthError) as a:
            self.login(password="Wrong-Password-1")
        with self.assertRaises(AuthError) as b:
            self.svc.authenticate("NOBODY-99", "Wrong-Password-1", "traffic_manager", "1.1.1.1")
        self.assertEqual(a.exception.code, "invalid_credentials")
        self.assertEqual(b.exception.code, "invalid_credentials")

    def test_correct_password_for_wrong_workspace_fails_generically(self):
        with self.assertRaises(AuthError) as ctx:
            self.login(slug="traffic", role="flood_manager")
        self.assertEqual(ctx.exception.code, "invalid_credentials")

    def test_lockout_after_repeated_failures_then_recovers(self):
        for _ in range(self.settings.max_failed_attempts):
            with self.assertRaises(AuthError):
                self.login(password="Wrong-Password-1", ip=f"10.0.1.{_}")
        with self.assertRaises(AuthError) as locked:      # even the correct password is refused now
            self.login()
        self.assertEqual(locked.exception.code, "locked")
        self.assertGreater(locked.exception.retry_after, 0)
        self.clock.advance(self.settings.lockout_minutes * 60 + 1)
        self.assertEqual(self.login().role, "traffic_manager")

    def test_success_resets_failure_counter(self):
        for i in range(self.settings.max_failed_attempts - 1):
            with self.assertRaises(AuthError):
                self.login(password="Wrong-Password-1", ip=f"10.0.2.{i}")
        self.login()
        for i in range(self.settings.max_failed_attempts - 1):   # would lock if the counter had not reset
            with self.assertRaises(AuthError) as e:
                self.login(password="Wrong-Password-1", ip=f"10.0.3.{i}")
            self.assertEqual(e.exception.code, "invalid_credentials")

    def test_disabled_account_cannot_log_in(self):
        self.svc.set_active(self.creds["parking"][0], False)
        with self.assertRaises(AuthError) as e:
            self.login(slug="parking")
        self.assertEqual(e.exception.code, "invalid_credentials")

    def test_ip_rate_limit(self):
        # Use unknown IDs so the per-account lockout does not interfere with the IP limiter.
        limit = self.settings.login_ip_limit
        for i in range(limit):
            with self.assertRaises(AuthError) as e:
                self.svc.authenticate(f"NOBODY-{i}", "Wrong-Password-1", "traffic_manager", "9.9.9.9")
            self.assertEqual(e.exception.code, "invalid_credentials")
        with self.assertRaises(AuthError) as e:
            self.login(ip="9.9.9.9")                    # blocked before credentials are even checked
        self.assertEqual(e.exception.code, "rate_limited")
        self.login(ip="8.8.8.8")                        # other addresses are unaffected
        self.clock.advance(self.settings.login_ip_window_seconds + 1)
        self.login(ip="9.9.9.9")                        # window passed

    # ---- sessions
    def test_session_lifecycle(self):
        manager = self.login()
        token, info = self.svc.create_session(manager, "1.1.1.1", "agent")
        self.assertNotIn(token, self.db.read_bytes().decode("latin-1"))   # only a hash is stored
        resolved = self.svc.resolve_session(token)
        self.assertEqual(resolved.manager.role, "traffic_manager")
        self.assertEqual(resolved.csrf_token, info.csrf_token)
        self.svc.revoke_session(token)
        self.assertIsNone(self.svc.resolve_session(token))

    def test_idle_timeout_and_sliding_activity(self):
        token, _ = self.svc.create_session(self.login())
        idle = self.settings.session_idle_minutes * 60
        self.clock.advance(idle - 60)
        self.assertIsNotNone(self.svc.resolve_session(token))     # activity inside the window...
        self.clock.advance(idle - 60)
        self.assertIsNotNone(self.svc.resolve_session(token))     # ...extends the session
        self.clock.advance(idle + 5)
        self.assertIsNone(self.svc.resolve_session(token))        # idle too long

    def test_absolute_expiry_even_with_activity(self):
        token, _ = self.svc.create_session(self.login())
        absolute = self.settings.session_absolute_hours * 3600
        step = self.settings.session_idle_minutes * 60 - 60
        elapsed, alive = 0, True
        while elapsed < absolute + step and alive:
            self.clock.advance(step)
            elapsed += step
            alive = self.svc.resolve_session(token) is not None
        self.assertFalse(alive)
        self.assertGreaterEqual(elapsed, absolute)

    def test_unknown_or_garbage_tokens(self):
        for bad in (None, "", "nope", "x" * 500):
            self.assertIsNone(self.svc.resolve_session(bad))

    def test_password_reset_ends_sessions_and_changes_password(self):
        old_pw = self.creds["flood"][1]
        token, _ = self.svc.create_session(self.login(slug="flood"))
        self.svc.reset_password(self.creds["flood"][0], "Brand-New-Passw0rd!")
        self.assertIsNone(self.svc.resolve_session(token))
        with self.assertRaises(AuthError):
            self.svc.authenticate(self.creds["flood"][0], old_pw, "flood_manager", "2.2.2.2")
        self.svc.authenticate(self.creds["flood"][0], "Brand-New-Passw0rd!", "flood_manager", "2.2.2.3")

    def test_disabling_manager_ends_sessions(self):
        token, _ = self.svc.create_session(self.login(slug="weather"))
        self.svc.set_active(self.creds["weather"][0], False)
        self.assertIsNone(self.svc.resolve_session(token))

    # ---- audit and acknowledgements
    def test_audit_trail_records_events_without_secrets(self):
        self.login()
        with self.assertRaises(AuthError):
            self.login(password="Wrong-Password-1")
        events = {e["event"] for e in self.svc.recent_audit(50)}
        self.assertTrue({"manager_created", "login_success", "login_failed"} <= events)
        blob = str(self.svc.recent_audit(200))
        self.assertNotIn(self.creds["traffic"][1], blob)
        self.assertNotIn("Wrong-Password-1", blob)

    def test_alert_acknowledgement_is_per_role(self):
        self.svc.acknowledge_alert("rain-2026-12-16-medium", "weather_manager", "WEATHER-T1")
        self.assertIn("rain-2026-12-16-medium", self.svc.acknowledgements("weather_manager"))
        self.assertNotIn("rain-2026-12-16-medium", self.svc.acknowledgements("flood_manager"))


class RateLimiterTests(unittest.TestCase):
    def test_sliding_window(self):
        clock = Clock()
        rl = RateLimiter(3, 60, clock)
        self.assertTrue(all(rl.check_and_hit("k") for _ in range(3)))
        self.assertFalse(rl.check_and_hit("k"))
        self.assertTrue(rl.check_and_hit("other"))
        clock.advance(61)
        self.assertTrue(rl.check_and_hit("k"))


class MigrationTests(TempDbCase):
    def test_init_is_idempotent_and_schema_versioned(self):
        path = self.db_path.with_name("mig.db")
        database.init_db(path)
        database.init_db(path)
        conn = sqlite3.connect(path)
        self.assertEqual(conn.execute("SELECT MAX(version) FROM schema_version").fetchone()[0], len(database.MIGRATIONS))
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertTrue({"managers", "sessions", "audit_log", "alert_acks", "schema_version"} <= tables)

    def test_role_constraint_enforced_by_database(self):
        path = self.db_path.with_name("constraint.db")
        database.init_db(path)
        conn = sqlite3.connect(path)
        with self.assertRaises(sqlite3.IntegrityError):
            conn.execute("INSERT INTO managers (manager_id, manager_id_norm, display_name, role, password_hash, created_at, password_changed_at)"
                         " VALUES ('a','a','a','superuser','x',1,1)")


if __name__ == "__main__":
    unittest.main()
