from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

from config.settings import DB_PATH
from database.db import get_connection


class AuditRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def log(self, action: str, entity_type: str, entity_id: str = "", details: str = "") -> None:
        with get_connection(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO audit_log (action, entity_type, entity_id, details)
                VALUES (?, ?, ?, ?);
                """,
                (action, entity_type, str(entity_id), details[:500]),
            )

    def list_recent(self, limit: int = 25) -> list[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                "SELECT * FROM audit_log ORDER BY id DESC LIMIT ?;",
                (max(1, min(limit, 200)),),
            ).fetchall()
            return [dict(row) for row in rows]


class SettingsRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def get(self, key: str, default: str = "") -> str:
        with get_connection(self.db_path) as conn:
            row = conn.execute("SELECT value FROM app_settings WHERE key = ?;", (key,)).fetchone()
            return str(row["value"]) if row else default

    def set(self, key: str, value: str) -> None:
        with get_connection(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO app_settings (key, value, updated_at)
                VALUES (?, ?, datetime('now'))
                ON CONFLICT(key) DO UPDATE SET
                    value = excluded.value,
                    updated_at = datetime('now');
                """,
                (key, value),
            )

    def get_bool(self, key: str, default: bool = False) -> bool:
        val = self.get(key, "1" if default else "0")
        return val in ("1", "true", "True", "yes")


class ProfileRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def get(self) -> dict[str, Any]:
        with get_connection(self.db_path) as conn:
            row = conn.execute("SELECT * FROM candidate_profile WHERE id = 1;").fetchone()
            if not row:
                conn.execute("INSERT OR IGNORE INTO candidate_profile (id) VALUES (1);")
                row = conn.execute("SELECT * FROM candidate_profile WHERE id = 1;").fetchone()
            data = dict(row)
            try:
                data["languages"] = json.loads(data.get("languages_json") or "[]")
            except json.JSONDecodeError:
                data["languages"] = []
            return data

    def upsert(self, profile: dict[str, Any]) -> None:
        languages_json = json.dumps(profile.get("languages", []), ensure_ascii=False)
        with get_connection(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO candidate_profile (
                    id, full_name, street, postal_code, city, canton, phone, email,
                    birth_date, nationality, languages_json, interests, experience_summary,
                    career_goal, base_motivation_text, linkedin_url, github_url,
                    portfolio_url, updated_at
                ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
                ON CONFLICT(id) DO UPDATE SET
                    full_name = excluded.full_name,
                    street = excluded.street,
                    postal_code = excluded.postal_code,
                    city = excluded.city,
                    canton = excluded.canton,
                    phone = excluded.phone,
                    email = excluded.email,
                    birth_date = excluded.birth_date,
                    nationality = excluded.nationality,
                    languages_json = excluded.languages_json,
                    interests = excluded.interests,
                    experience_summary = excluded.experience_summary,
                    career_goal = excluded.career_goal,
                    base_motivation_text = excluded.base_motivation_text,
                    linkedin_url = excluded.linkedin_url,
                    github_url = excluded.github_url,
                    portfolio_url = excluded.portfolio_url,
                    updated_at = datetime('now');
                """,
                (
                    profile.get("full_name", "").strip(),
                    profile.get("street", "").strip(),
                    profile.get("postal_code", "").strip(),
                    profile.get("city", "").strip(),
                    profile.get("canton", "").strip().upper(),
                    profile.get("phone", "").strip(),
                    profile.get("email", "").strip(),
                    profile.get("birth_date", "").strip(),
                    profile.get("nationality", "").strip(),
                    languages_json,
                    profile.get("interests", "").strip(),
                    profile.get("experience_summary", "").strip(),
                    profile.get("career_goal", "").strip(),
                    profile.get("base_motivation_text", "").strip(),
                    profile.get("linkedin_url", "").strip(),
                    profile.get("github_url", "").strip(),
                    profile.get("portfolio_url", "").strip(),
                ),
            )

    def update_base_motivation(self, text: str) -> None:
        with get_connection(self.db_path) as conn:
            conn.execute(
                """
                UPDATE candidate_profile
                SET base_motivation_text = ?, updated_at = datetime('now')
                WHERE id = 1;
                """,
                (text.strip(),),
            )


class DocumentRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def add(
        self,
        doc_type: str,
        original_filename: str,
        stored_filename: str,
        mime_type: str,
        file_size_bytes: int,
        sha256_hash: str,
        extracted_text: str = "",
        extraction_warning: str = "",
        is_default_attachment: bool = False,
    ) -> int:
        with get_connection(self.db_path) as conn:
            cur = conn.execute(
                """
                INSERT INTO documents (
                    doc_type, original_filename, stored_filename, mime_type,
                    file_size_bytes, sha256_hash, extracted_text,
                    extraction_warning, is_active, is_default_attachment
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?);
                """,
                (
                    doc_type,
                    original_filename,
                    stored_filename,
                    mime_type,
                    int(file_size_bytes),
                    sha256_hash,
                    extracted_text,
                    extraction_warning,
                    1 if is_default_attachment else 0,
                ),
            )
            return int(cur.lastrowid)

    def find_by_hash(self, sha256_hash: str) -> Optional[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            row = conn.execute(
                "SELECT * FROM documents WHERE sha256_hash = ? LIMIT 1;",
                (sha256_hash,),
            ).fetchone()
            return dict(row) if row else None

    def get_by_id(self, doc_id: int) -> Optional[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            row = conn.execute("SELECT * FROM documents WHERE id = ?;", (doc_id,)).fetchone()
            return dict(row) if row else None

    def list_all(self, doc_type: Optional[str] = None) -> list[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            if doc_type:
                rows = conn.execute(
                    "SELECT * FROM documents WHERE doc_type = ? ORDER BY uploaded_at DESC, id DESC;",
                    (doc_type,),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM documents ORDER BY uploaded_at DESC, id DESC;"
                ).fetchall()
            return [dict(row) for row in rows]

    def update_flags(self, doc_id: int, is_active: bool, is_default_attachment: bool) -> None:
        with get_connection(self.db_path) as conn:
            conn.execute(
                """
                UPDATE documents
                SET is_active = ?, is_default_attachment = ?
                WHERE id = ?;
                """,
                (1 if is_active else 0, 1 if is_default_attachment else 0, doc_id),
            )

    def delete(self, doc_id: int) -> Optional[dict[str, Any]]:
        existing = self.get_by_id(doc_id)
        if not existing:
            return None
        with get_connection(self.db_path) as conn:
            conn.execute("DELETE FROM documents WHERE id = ?;", (doc_id,))
        return existing


class GradeRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def add(
        self,
        period_label: str,
        subject: str,
        grade_value: float,
        scale_max: float = 6.0,
        notes: str = "",
    ) -> int:
        with get_connection(self.db_path) as conn:
            cur = conn.execute(
                """
                INSERT INTO grades (period_label, subject, grade_value, scale_max, notes)
                VALUES (?, ?, ?, ?, ?);
                """,
                (period_label.strip(), subject.strip(), float(grade_value), float(scale_max), notes.strip()),
            )
            return int(cur.lastrowid)

    def list_all(self) -> list[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                "SELECT * FROM grades ORDER BY period_label DESC, subject ASC;"
            ).fetchall()
            return [dict(row) for row in rows]

    def delete(self, grade_id: int) -> None:
        with get_connection(self.db_path) as conn:
            conn.execute("DELETE FROM grades WHERE id = ?;", (grade_id,))


class CertificateRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def add(
        self,
        title: str,
        issuer: str = "",
        issue_date: str = "",
        description: str = "",
        document_id: Optional[int] = None,
    ) -> int:
        with get_connection(self.db_path) as conn:
            cur = conn.execute(
                """
                INSERT INTO certificates (title, issuer, issue_date, description, document_id)
                VALUES (?, ?, ?, ?, ?);
                """,
                (title.strip(), issuer.strip(), issue_date.strip(), description.strip(), document_id),
            )
            return int(cur.lastrowid)

    def list_all(self) -> list[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                """
                SELECT c.*, d.original_filename AS document_filename
                FROM certificates c
                LEFT JOIN documents d ON d.id = c.document_id
                ORDER BY c.issue_date DESC, c.id DESC;
                """
            ).fetchall()
            return [dict(row) for row in rows]

    def delete(self, cert_id: int) -> None:
        with get_connection(self.db_path) as conn:
            conn.execute("DELETE FROM certificates WHERE id = ?;", (cert_id,))


class SkillRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def add(self, category: str, name: str, proficiency: str = "", notes: str = "") -> int:
        with get_connection(self.db_path) as conn:
            cur = conn.execute(
                """
                INSERT INTO skills (category, name, proficiency, notes)
                VALUES (?, ?, ?, ?);
                """,
                (category, name.strip(), proficiency.strip(), notes.strip()),
            )
            return int(cur.lastrowid)

    def list_all(self) -> list[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                "SELECT * FROM skills ORDER BY category ASC, name ASC;"
            ).fetchall()
            return [dict(row) for row in rows]

    def delete(self, skill_id: int) -> None:
        with get_connection(self.db_path) as conn:
            conn.execute("DELETE FROM skills WHERE id = ?;", (skill_id,))


class MetricsRepository:
    """Liefert reale Zaehlerstaende aus SQLite (ohne Dummy-Werte)."""

    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def get_counts(self) -> dict[str, int]:
        with get_connection(self.db_path) as conn:
            def count(sql: str) -> int:
                row = conn.execute(sql).fetchone()
                return int(row[0]) if row else 0

            return {
                "companies": count("SELECT COUNT(*) FROM companies;"),
                "letters": count("SELECT COUNT(*) FROM motivation_letters;"),
                "documents": count("SELECT COUNT(*) FROM documents;"),
                "drafts": count("SELECT COUNT(*) FROM applications WHERE status = 'draft';"),
                "awaiting_confirmation": count(
                    "SELECT COUNT(*) FROM applications WHERE status = 'awaiting_confirmation';"
                ),
                "sent": count("SELECT COUNT(*) FROM applications WHERE status = 'sent';"),
                "responses": count(
                    "SELECT COUNT(*) FROM applications WHERE status = 'response_received';"
                ),
                "interviews": count(
                    "SELECT COUNT(*) FROM applications WHERE status = 'interview';"
                ),
                "rejected": count(
                    "SELECT COUNT(*) FROM applications WHERE status = 'rejected';"
                ),
            }


class ProfessionCatalogRepository:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path

    def count(self) -> int:
        with get_connection(self.db_path) as conn:
            row = conn.execute("SELECT COUNT(*) FROM professions_catalog;").fetchone()
            return int(row[0]) if row else 0

    def list_all(self) -> list[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                "SELECT * FROM professions_catalog ORDER BY level ASC, title_de ASC;"
            ).fetchall()
            return [dict(row) for row in rows]

    def get_by_code(self, code: str) -> Optional[dict[str, Any]]:
        with get_connection(self.db_path) as conn:
            row = conn.execute(
                "SELECT * FROM professions_catalog WHERE code = ?;",
                (code,),
            ).fetchone()
            return dict(row) if row else None

    def upsert_many(self, rows: list[dict[str, str]], overwrite: bool = False) -> int:
        if not rows:
            return 0
        sql = (
            """
            INSERT INTO professions_catalog (
                code, level, title_de, title_it, title_ru, keywords, official_url, source, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
            ON CONFLICT(code) DO UPDATE SET
                level = excluded.level,
                title_de = excluded.title_de,
                title_it = excluded.title_it,
                title_ru = excluded.title_ru,
                keywords = excluded.keywords,
                official_url = excluded.official_url,
                source = excluded.source,
                updated_at = datetime('now');
            """
            if overwrite
            else """
            INSERT OR IGNORE INTO professions_catalog (
                code, level, title_de, title_it, title_ru, keywords, official_url, source
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?);
            """
        )
        params = [
            (
                r["code"].strip(),
                r.get("level", "EFZ/AFC").strip() or "EFZ/AFC",
                r["title_de"].strip(),
                r.get("title_it", "").strip(),
                r.get("title_ru", "").strip(),
                r.get("keywords", "").strip(),
                r.get("official_url", "").strip(),
                r.get("source", "import").strip(),
            )
            for r in rows
            if r.get("code") and r.get("title_de")
        ]
        with get_connection(self.db_path) as conn:
            cur = conn.executemany(sql, params)
            return int(cur.rowcount if cur.rowcount != -1 else len(params))