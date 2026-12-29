import unittest

import helpers  # noqa: F401  (sets up sys.path)
from app.core import security


class PasswordHashingTests(unittest.TestCase):
    def test_roundtrip_and_wrong_password(self):
        stored = security.hash_password("correct horse battery")
        self.assertTrue(security.verify_password("correct horse battery", stored))
        self.assertFalse(security.verify_password("correct horse batterY", stored))

    def test_hash_is_salted_and_not_plaintext(self):
        a, b = security.hash_password("same-password-123"), security.hash_password("same-password-123")
        self.assertNotEqual(a, b)
        self.assertNotIn("same-password-123", a)
        self.assertTrue(a.startswith("scrypt$"))

    def test_malformed_hashes_fail_closed(self):
        for bad in ("", "plain", "scrypt$1$2", "md5$1$1$1$AA==$BB==", "scrypt$x$y$z$!!$!!"):
            self.assertFalse(security.verify_password("anything", bad), bad)

    def test_tokens(self):
        t1, t2 = security.new_token(), security.new_token()
        self.assertNotEqual(t1, t2)
        self.assertGreaterEqual(len(t1), 40)
        self.assertNotEqual(security.hash_token(t1), t1)
        self.assertEqual(security.hash_token(t1), security.hash_token(t1))
        self.assertTrue(security.constant_time_equals("abc", "abc"))
        self.assertFalse(security.constant_time_equals("abc", "abd"))


class PasswordPolicyTests(unittest.TestCase):
    def test_rejects_short_and_trivial(self):
        self.assertTrue(security.password_policy_errors("short"))
        self.assertTrue(security.password_policy_errors("aaaaaaaaaaaaaaaa"))

    def test_rejects_password_containing_manager_id(self):
        self.assertTrue(security.password_policy_errors("xxFLOOD-01xxyyzz", "FLOOD-01"))

    def test_accepts_good_password(self):
        self.assertEqual(security.password_policy_errors("Tr1cky-Passphrase-42", "TRAFFIC-01"), [])

    def test_generated_passwords_pass_policy_and_differ(self):
        seen = {security.generate_password() for _ in range(20)}
        self.assertEqual(len(seen), 20)
        for pw in seen:
            self.assertEqual(security.password_policy_errors(pw), [])
            self.assertGreaterEqual(len(pw), 18)


if __name__ == "__main__":
    unittest.main()
