"""Authentication service: accounts, login with lockout, server-side sessions, audit log.

Pure standard library (sqlite3 + hashlib). All time is injected through `clock` so the
behaviour (lockout, idle timeout, absolute expiry) is fully testable.
"""

from __future__ import annotations

import re
import time
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Deque, Dict, List, Optional, Tuple

from ..core import database, security
from ..core.config import Settings

MANAGER_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,31}$")


class AuthError(Exception):
    """Raised for any failed authentication. `code` is safe to show to the client."""

    def __init__(self, code: str, retry_after: int = 0):
        super().__init__(code)
        self.code = code
        self.retry_after = retry_after


@dataclass(frozen=True)
class ManagerInfo:
    pk: int
    manager_id: str
    display_name: str
    role: str


@dataclass(frozen=True)
class SessionInfo:
    manager: ManagerInfo
    csrf_token: str
    created_at: int
    expires_at: int          # absolute expiry (epoch seconds)
    idle_expires_at: int     # epoch seconds, moves forward with activity
    session_pk: int


class RateLimiter:
    """Sliding-window limiter held in memory (single-server scope)."""

    def __init__(self, limit: int, window_seconds: int, clock: Callable[[], float] = time.time):
        self.limit = limit
        self.window = window_seconds
        self.clock = clock
        self._events: Dict[str, Deque[float]] = defaultdict(deque)

    def _trim(self, key: str) -> Deque[float]:
        q = self._events[key]
        cutoff = self.clock() - self.window
        while q and q[0] <= cutoff:
            q.popleft()
        return q

    def allow(self, key: str) -> bool:
        """True if one more event is allowed (does not record)."""
        return len(self._trim(key)) < self.limit

    def hit(self, key: str) -> None:
        self._trim(key).append(self.clock())

    def check_and_hit(self, key: str) -> bool:
        if not self.allow(key):
            return False
        self.hit(key)
        return True


def normalize_manager_id(manager_id: str) -> str:
    return manager_id.strip().lower()


class AuthService:
    def __init__(self, db_path: Path | str, settings: Settings, clock: Callable[[], float] = time.time):
        self.db_path = db_path
        self.settings = settings
        self.clock = clock
        self.login_limiter = RateLimiter(settings.login_ip_limit, settings.login_ip_window_seconds, clock)
        self.scenario_limiter = RateLimiter(settings.scenario_runs_per_minute, 60, clock)
        database.init_db(db_path)

    # ---------------------------------------------------------------- helpers
    def _now(self) -> int:
        return int(self.clock())

    def audit(self, event: str, manager_id: Optional[str] = None, role: Optional[str] = None,
              ip: Optional[str] = None, detail: Optional[str] = None) -> None:
        with database.db(self.db_path) as conn:
            conn.execute(
                "INSERT INTO audit_log (ts, event, manager_id, role, ip, detail) VALUES (?,?,?,?,?,?)",
                (self._now(), event, manager_id, role, ip, (detail or "")[:500] or None),
            )

    # --------------------------------------------------------------- accounts
    def create_manager(self, manager_id: str, role: str, display_name: str, password: str) -> ManagerInfo:
        manager_id = manager_id.strip()
        if not MANAGER_ID_PATTERN.match(manager_id):
            raise ValueError("Manager ID must be 3-32 characters: letters, digits, '.', '_' or '-'.")
        if role not in database.ROLES:
            raise ValueError(f"Unknown role '{role}'.")
        problems = security.password_policy_errors(password, manager_id)
        if problems:
            raise ValueError(" ".join(problems))
        now = self._now()
        with database.db(self.db_path) as conn:
            try:
                cur = conn.execute(
                    "INSERT INTO managers (manager_id, manager_id_norm, display_name, role, password_hash,"
                    " created_at, password_changed_at) VALUES (?,?,?,?,?,?,?)",
                    (manager_id, normalize_manager_id(manager_id), display_name.strip() or manager_id, role,
                     security.hash_password(password), now, now),
                )
            except Exception as exc:  # sqlite3.IntegrityError for duplicates
                if "UNIQUE" in str(exc):
                    raise ValueError(f"Manager ID '{manager_id}' already exists.") from exc
                raise
            pk = cur.lastrowid
        self.audit("manager_created", manager_id, role)
        return ManagerInfo(pk, manager_id, display_name.strip() or manager_id, role)

    def reset_password(self, manager_id: str, new_password: str) -> None:
        norm = normalize_manager_id(manager_id)
        with database.db(self.db_path) as conn:
            row = conn.execute("SELECT * FROM managers WHERE manager_id_norm = ?", (norm,)).fetchone()
            if row is None:
                raise ValueError(f"No manager with ID '{manager_id}'.")
            problems = security.password_policy_errors(new_password, row["manager_id"])
            if problems:
                raise ValueError(" ".join(problems))
            now = self._now()
            conn.execute(
                "UPDATE managers SET password_hash=?, password_changed_at=?, failed_attempts=0, locked_until=0 WHERE id=?",
                (security.hash_password(new_password), now, row["id"]),
            )
            conn.execute("UPDATE sessions SET revoked_at=? WHERE manager_pk=? AND revoked_at IS NULL", (now, row["id"]))
        self.audit("password_reset", row["manager_id"], row["role"])

    def set_active(self, manager_id: str, active: bool) -> None:
        norm = normalize_manager_id(manager_id)
        with database.db(self.db_path) as conn:
            row = conn.execute("SELECT id, manager_id, role FROM managers WHERE manager_id_norm=?", (norm,)).fetchone()
            if row is None:
                raise ValueError(f"No manager with ID '{manager_id}'.")
            conn.execute("UPDATE managers SET is_active=? WHERE id=?", (1 if active else 0, row["id"]))
            if not active:
                conn.execute("UPDATE sessions SET revoked_at=? WHERE manager_pk=? AND revoked_at IS NULL",
                             (self._now(), row["id"]))
        self.audit("manager_enabled" if active else "manager_disabled", row["manager_id"], row["role"])

    def list_managers(self) -> List[dict]:
        with database.db(self.db_path) as conn:
            rows = conn.execute(
                "SELECT manager_id, display_name, role, is_active, last_login_at, created_at FROM managers ORDER BY id"
            ).fetchall()
        return [dict(r) for r in rows]

    # ------------------------------------------------------------------ login
    def authenticate(self, manager_id: str, password: str, role: str, ip: str = "") -> ManagerInfo:
        """Verify credentials for the selected manager workspace. Raises AuthError."""
        if not self.login_limiter.check_and_hit(ip or "unknown"):
            self.audit("login_rate_limited", None, None, ip)
            raise AuthError("rate_limited", retry_after=self.settings.login_ip_window_seconds)

        norm = normalize_manager_id(manager_id)[:64]
        now = self._now()
        with database.db(self.db_path) as conn:
            row = conn.execute("SELECT * FROM managers WHERE manager_id_norm = ?", (norm,)).fetchone()

            if row is None or not row["is_active"]:
                security.dummy_verify(password)  # keep timing similar to a real check
                self.audit("login_failed", manager_id[:64], role, ip, "unknown_or_disabled")
                raise AuthError("invalid_credentials")

            if row["locked_until"] > now:
                self.audit("login_blocked", row["manager_id"], row["role"], ip, "account_locked")
                raise AuthError("locked", retry_after=row["locked_until"] - now)

            password_ok = security.verify_password(password, row["password_hash"])
            if not password_ok or row["role"] != role:
                failed = row["failed_attempts"] + 1
                locked_until = 0
                if failed >= self.settings.max_failed_attempts:
                    locked_until = now + self.settings.lockout_minutes * 60
                    failed = 0
                conn.execute("UPDATE managers SET failed_attempts=?, locked_until=? WHERE id=?",
                             (failed, locked_until, row["id"]))
                detail = "bad_password" if not password_ok else "role_mismatch"
                reason_row = (row["manager_id"], row["role"], ip, detail)
            else:
                conn.execute("UPDATE managers SET failed_attempts=0, locked_until=0, last_login_at=? WHERE id=?",
                             (now, row["id"]))
                reason_row = None

        if reason_row is not None:
            self.audit("login_failed", *reason_row)
            if reason_row[3] and locked_until:
                self.audit("account_locked", row["manager_id"], row["role"], ip)
            raise AuthError("invalid_credentials")

        self.audit("login_success", row["manager_id"], row["role"], ip)
        return ManagerInfo(row["id"], row["manager_id"], row["display_name"], row["role"])

    # --------------------------------------------------------------- sessions
    def create_session(self, manager: ManagerInfo, ip: str = "", user_agent: str = "") -> Tuple[str, SessionInfo]:
        token = security.new_token()
        csrf = security.new_token()
        now = self._now()
        expires = now + self.settings.session_absolute_hours * 3600
        with database.db(self.db_path) as conn:
            cur = conn.execute(
                "INSERT INTO sessions (token_hash, manager_pk, csrf_token, created_at, last_seen_at, expires_at, ip, user_agent)"
                " VALUES (?,?,?,?,?,?,?,?)",
                (security.hash_token(token), manager.pk, csrf, now, now, expires, ip[:64], user_agent[:200]),
            )
            pk = cur.lastrowid
            # opportunistic cleanup of long-dead sessions
            conn.execute("DELETE FROM sessions WHERE expires_at < ?", (now - 86400,))
        info = SessionInfo(manager, csrf, now, expires, now + self.settings.session_idle_minutes * 60, pk)
        return token, info

    def resolve_session(self, token: Optional[str]) -> Optional[SessionInfo]:
        """Return the live session for a cookie token, or None (unknown/expired/revoked)."""
        if not token or len(token) > 200:
            return None
        now = self._now()
        idle = self.settings.session_idle_minutes * 60
        with database.db(self.db_path) as conn:
            row = conn.execute(
                "SELECT s.id AS sid, s.csrf_token, s.created_at, s.last_seen_at, s.expires_at, s.revoked_at,"
                " m.id AS mid, m.manager_id, m.display_name, m.role, m.is_active"
                " FROM sessions s JOIN managers m ON m.id = s.manager_pk WHERE s.token_hash = ?",
                (security.hash_token(token),),
            ).fetchone()
            if row is None or row["revoked_at"] is not None or not row["is_active"]:
                return None
            if now >= row["expires_at"] or now - row["last_seen_at"] > idle:
                return None
            last_seen = row["last_seen_at"]
            if now - last_seen >= 30:  # throttle writes
                conn.execute("UPDATE sessions SET last_seen_at=? WHERE id=?", (now, row["sid"]))
                last_seen = now
        manager = ManagerInfo(row["mid"], row["manager_id"], row["display_name"], row["role"])
        return SessionInfo(manager, row["csrf_token"], row["created_at"], row["expires_at"], last_seen + idle, row["sid"])

    def revoke_session(self, token: Optional[str]) -> None:
        if not token:
            return
        with database.db(self.db_path) as conn:
            conn.execute("UPDATE sessions SET revoked_at=? WHERE token_hash=? AND revoked_at IS NULL",
                         (self._now(), security.hash_token(token)))

    # ------------------------------------------------------------ alert acks
    def acknowledge_alert(self, alert_id: str, role: str, manager_id: str) -> int:
        now = self._now()
        with database.db(self.db_path) as conn:
            conn.execute(
                "INSERT OR IGNORE INTO alert_acks (alert_id, role, manager_id, acknowledged_at) VALUES (?,?,?,?)",
                (alert_id, role, manager_id, now),
            )
            row = conn.execute("SELECT acknowledged_at FROM alert_acks WHERE alert_id=? AND role=?", (alert_id, role)).fetchone()
        self.audit("alert_acknowledged", manager_id, role, None, alert_id)
        return row["acknowledged_at"]

    def acknowledgements(self, role: str) -> Dict[str, dict]:
        with database.db(self.db_path) as conn:
            rows = conn.execute("SELECT alert_id, manager_id, acknowledged_at FROM alert_acks WHERE role=?", (role,)).fetchall()
        return {r["alert_id"]: {"by": r["manager_id"], "at": r["acknowledged_at"]} for r in rows}

    def recent_audit(self, limit: int = 50) -> List[dict]:
        with database.db(self.db_path) as conn:
            rows = conn.execute("SELECT ts, event, manager_id, role, ip, detail FROM audit_log ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]
