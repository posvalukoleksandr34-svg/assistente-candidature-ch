from __future__ import annotations

import hashlib
import os
import re
import uuid
from pathlib import Path

from config.settings import ALLOWED_UPLOAD_EXTENSIONS, MAX_UPLOAD_SIZE_BYTES, UPLOADS_DIR

_SAFE_NAME_RE = re.compile(r"[^A-Za-z0-9._\-]+")

_MAGIC_SIGNATURES: dict[str, tuple[bytes, ...]] = {
    ".pdf": (b"%PDF-",),
    ".docx": (b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08"),
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".jpg": (b"\xff\xd8\xff",),
    ".jpeg": (b"\xff\xd8\xff",),
}


def sanitize_filename(filename: str) -> str:
    """Entfernt Pfadteile und gefaehrliche Zeichen aus einem Dateinamen."""
    base = Path(filename or "dokument").name
    cleaned = _SAFE_NAME_RE.sub("_", base).strip("._")
    return cleaned[:150] if cleaned else "dokument"


def validate_upload(filename: str, content: bytes) -> tuple[str, str]:
    """Prueft Erweiterung, Groesse und Magic Bytes; gibt (ext, sha256) zurueck."""
    if not content:
        raise ValueError("Die hochgeladene Datei ist leer.")

    if len(content) > MAX_UPLOAD_SIZE_BYTES:
        raise ValueError("Die Datei überschreitet das zulässige Grössenlimit.")

    ext = Path(filename or "").suffix.lower()
    if ext not in ALLOWED_UPLOAD_EXTENSIONS:
        allowed = ", ".join(sorted(ALLOWED_UPLOAD_EXTENSIONS))
        raise ValueError(f"Dateityp '{ext or 'unbekannt'}' ist nicht erlaubt. Erlaubt: {allowed}")

    if ext == ".txt":
        if b"\x00" in content:
            raise ValueError("Textdatei enthält ungültige Binärdaten.")
    else:
        signatures = _MAGIC_SIGNATURES.get(ext, ())
        if signatures and not any(content.startswith(sig) for sig in signatures):
            raise ValueError(
                f"Dateiinhalt passt nicht zur Erweiterung '{ext}' (ungültige Dateisignatur)."
            )

    sha256_hash = hashlib.sha256(content).hexdigest()
    return ext, sha256_hash


def resolve_safe_path(base_dir: Path, filename: str) -> Path:
    """Verhindert Path-Traversal-Angriffe und erzwingt Verbleib im erlaubten Ordner."""
    if not filename or "/" in filename or "\\" in filename or ".." in filename:
        raise ValueError("Ungültiger Dateiname.")
    resolved_base = base_dir.resolve()
    candidate = (resolved_base / filename).resolve()
    try:
        candidate.relative_to(resolved_base)
    except ValueError as exc:
        raise ValueError("Pfad liegt ausserhalb des erlaubten Verzeichnisses.") from exc
    return candidate


def save_uploaded_file(
    original_filename: str,
    content: bytes,
    target_dir: Path = UPLOADS_DIR,
) -> tuple[str, str, str]:
    """Speichert eine gepruefte Datei unter UUID-Namen lokal ab."""
    ext, sha256_hash = validate_upload(original_filename, content)
    target_dir.mkdir(parents=True, exist_ok=True)
    stored_filename = f"{uuid.uuid4().hex}{ext}"
    dest = resolve_safe_path(target_dir, stored_filename)
    dest.write_bytes(content)
    try:
        os.chmod(dest, 0o600)
    except OSError:
        pass
    return stored_filename, sha256_hash, ext


def secure_delete_file(file_path: Path, allowed_root: Path) -> bool:
    """Ueberschreibt eine Datei vor dem Entfernen (Best-Effort auf lokalen Datentraegern)."""
    resolved_root = allowed_root.resolve()
    resolved_target = file_path.resolve()
    try:
        resolved_target.relative_to(resolved_root)
    except ValueError as exc:
        raise ValueError("Löschpfad liegt ausserhalb des erlaubten Verzeichnisses.") from exc

    if not resolved_target.exists() or not resolved_target.is_file():
        return False

    size = resolved_target.stat().st_size
    if size > 0:
        try:
            with resolved_target.open("r+b") as fh:
                remaining = size
                chunk = b"\x00" * 65536
                while remaining > 0:
                    write_len = min(remaining, len(chunk))
                    fh.write(chunk[:write_len])
                    remaining -= write_len
                fh.flush()
                os.fsync(fh.fileno())
        except OSError:
            pass
    resolved_target.unlink()
    return True


def clear_directory_contents(target_dir: Path, allowed_root: Path) -> int:
    """Entfernt alle Dateien innerhalb eines Unterordners von allowed_root."""
    if not target_dir.exists():
        return 0
    deleted = 0
    for item in list(target_dir.iterdir()):
        if item.is_file():
            if secure_delete_file(item, allowed_root):
                deleted += 1
    return deleted


def mask_secret(value: str) -> str:
    """Zeigt nur Anfang/Ende eines API-Schluessels fuer die Einstellungsseite."""
    cleaned = (value or "").strip()
    if not cleaned:
        return ""
    if len(cleaned) <= 8:
        return "*" * len(cleaned)
    return f"{cleaned[:4]}…{cleaned[-4:]}"