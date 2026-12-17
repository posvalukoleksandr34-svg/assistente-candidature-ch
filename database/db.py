from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from config.settings import DB_PATH, ensure_directories
from database.schema import SCHEMA_SQL


@contextmanager
def get_connection(db_path: Path = DB_PATH) -> Iterator[sqlite3.Connection]:
    """Stellt eine sichere SQLite-Verbindung mit WAL und Foreign Keys bereit."""
    ensure_directories()
    conn = sqlite3.connect(str(db_path), timeout=15.0)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA busy_timeout = 5000;")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Path = DB_PATH) -> None:
    """Initialisiert alle Tabellen und legt leere Profil-Zeile (id=1) an."""
    with get_connection(db_path) as conn:
        conn.executescript(SCHEMA_SQL)
        conn.execute("INSERT OR IGNORE INTO candidate_profile (id) VALUES (1);")


def wipe_database_tables(db_path: Path = DB_PATH) -> None:
    """Loescht saemtliche Benutzer-, Firmen- und Bewerbungsdaten unwiderruflich."""
    tables_in_order = (
        "applications",
        "motivation_letters",
        "companies",
        "certificates",
        "grades",
        "skills",
        "documents",
        "audit_log",
        "app_settings",
        "candidate_profile",
    )
    with get_connection(db_path) as conn:
        for table in tables_in_order:
            conn.execute(f"DELETE FROM {table};")
        conn.execute("INSERT OR IGNORE INTO candidate_profile (id) VALUES (1);")
        conn.execute("DELETE FROM sqlite_sequence;")