from __future__ import annotations

import io
import logging
from dataclasses import dataclass

logger = logging.getLogger("bewerbung_assistant.parser")


@dataclass(frozen=True)
class ParseResult:
    text: str
    warning: str = ""
    needs_ocr: bool = False


def extract_text_from_bytes(content: bytes, ext: str) -> ParseResult:
    """Extrahiert echten Text aus PDF, DOCX oder TXT ohne Inhalte zu erfinden."""
    normalized_ext = ext.lower()

    if normalized_ext == ".txt":
        for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
            try:
                return ParseResult(text=content.decode(encoding).strip())
            except UnicodeDecodeError:
                continue
        return ParseResult(text="", warning="Textkodierung konnte nicht erkannt werden.")

    if normalized_ext == ".pdf":
        try:
            from pypdf import PdfReader

            reader = PdfReader(io.BytesIO(content))
            chunks: list[str] = []
            for page in reader.pages:
                page_text = page.extract_text() or ""
                if page_text.strip():
                    chunks.append(page_text.strip())
            full_text = "\n\n".join(chunks).strip()
            if not full_text:
                return ParseResult(
                    text="",
                    warning=(
                        "Kein auslesbarer Text im PDF gefunden (vermutlich ein Scan). "
                        "Das Original wird trotzdem sicher als Anhang gespeichert."
                    ),
                    needs_ocr=True,
                )
            return ParseResult(text=full_text)
        except Exception as exc:
            logger.warning("PDF-Extraktion fehlgeschlagen: %s", exc)
            return ParseResult(
                text="",
                warning="PDF konnte nicht automatisch ausgelesen werden. Datei ist dennoch gespeichert.",
            )

    if normalized_ext == ".docx":
        try:
            from docx import Document

            doc = Document(io.BytesIO(content))
            parts: list[str] = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
            for table in doc.tables:
                for row in table.rows:
                    cells = [c.text.strip() for c in row.cells if c.text.strip()]
                    if cells:
                        parts.append(" | ".join(cells))
            full_text = "\n".join(parts).strip()
            if not full_text:
                return ParseResult(
                    text="",
                    warning="Keine lesbaren Textabschnitte in der DOCX-Datei gefunden.",
                )
            return ParseResult(text=full_text)
        except Exception as exc:
            logger.warning("DOCX-Extraktion fehlgeschlagen: %s", exc)
            return ParseResult(
                text="",
                warning="DOCX konnte nicht automatisch ausgelesen werden.",
            )

    if normalized_ext in (".png", ".jpg", ".jpeg"):
        return ParseResult(
            text="",
            warning="Bilddatei gespeichert. Automatische Texterkennung (OCR) ist nicht aktiviert.",
            needs_ocr=True,
        )

    return ParseResult(text="", warning="Dateiformat wird für Textextraktion nicht unterstützt.")