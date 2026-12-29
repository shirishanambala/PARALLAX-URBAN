"""SQLite access for credentials, sessions, audit log and alert acknowledgements.

The database file (data/sqlite/parallax.db by default) is created at runtime. It never
touches any dataset. Uses only the standard library `sqlite3` module.
"""

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

ROLES = ("weather_manager", "flood_manager", "traffic_manager", "parking_manager")

# Each entry is applied once, in order. Never edit an applied migration: append a new one.
MIGRATIONS = [
    # --- version 1 ---
    """
    CREATE TABLE managers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        manager_id TEXT NOT NULL,
        manager_id_norm TEXT NOT NULL UNIQUE,
        display_name TEXT NOT NULL,
        role TEXT NOT NULL CHECK (role IN ('weather_manager','flood_manager','traffic_manager','parking_manager')),
        password_hash TEXT NOT NULL,
        is_active INTEGER NOT NULL DEFAULT 1,
        failed_attempts INTEGER NOT NULL DEFAULT 0,
        locked_until INTEGER NOT NULL DEFAULT 0,
        created_at INTEGER NOT NULL,
        last_login_at INTEGER,
        password_changed_at INTEGER NOT NULL
    );
    CREATE TABLE sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        token_hash TEXT NOT NULL UNIQUE,
        manager_pk INTEGER NOT NULL REFERENCES managers(id) ON DELETE CASCADE,
        csrf_token TEXT NOT NULL,
        created_at INTEGER NOT NULL,
        last_seen_at INTEGER NOT NULL,
        expires_at INTEGER NOT NULL,
        revoked_at INTEGER,
        ip TEXT,
        user_agent TEXT
    );
    CREATE INDEX idx_sessions_manager ON sessions(manager_pk);
    CREATE TABLE audit_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts INTEGER NOT NULL,
        event TEXT NOT NULL,
        manager_id TEXT,
        role TEXT,
        ip TEXT,
        detail TEXT
    );
    CREATE TABLE alert_acks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alert_id TEXT NOT NULL,
        role TEXT NOT NULL,
        manager_id TEXT NOT NULL,
        acknowledged_at INTEGER NOT NULL,
        UNIQUE (alert_id, role)
    );
    """,
]


def connect(db_path: Path | str) -> sqlite3.Connection:
    path = Path(db_path)
    if str(path) != ":memory:":
        path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path), timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    return conn


def init_db(db_path: Path | str) -> None:
    """Create the database and apply any pending migrations (idempotent)."""
    conn = connect(db_path)
    try:
        if str(db_path) != ":memory:":
            conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("CREATE TABLE IF NOT EXISTS schema_version (version INTEGER NOT NULL)")
        row = conn.execute("SELECT MAX(version) AS v FROM schema_version").fetchone()
        current = row["v"] if row and row["v"] is not None else 0
        for index, script in enumerate(MIGRATIONS, start=1):
            if index > current:
                conn.executescript(script)
                conn.execute("INSERT INTO schema_version (version) VALUES (?)", (index,))
                conn.commit()
    finally:
        conn.close()


@contextmanager
def db(db_path: Path | str) -> Iterator[sqlite3.Connection]:
    """Short-lived connection that commits on success and rolls back on error."""
    conn = connect(db_path)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
