from __future__ import annotations

import logging
import re
from logging.handlers import RotatingFileHandler

from config.settings import LOGS_DIR, ensure_directories, get_settings

_SECRET_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"sk-[A-Za-z0-9_\-]{16,}"), "sk-[REDACTED]"),
    (re.compile(r"(?i)(bearer\s+)[A-Za-z0-9\-._~+/]+=*"), r"\1[REDACTED]"),
    (re.compile(r"(?i)(api[_\-]?key[\"']?\s*[:=]\s*[\"']?)[^\"'\s,}]+"), r"\1[REDACTED]"),
    (re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"), "[EMAIL_REDACTED]"),
)


class RedactingFilter(logging.Filter):
    """Maskiert API-Schluessel, Tokens und E-Mail-Adressen in Log-Ausgaben."""

    def filter(self, record: logging.LogRecord) -> bool:
        try:
            message = record.getMessage()
            for pattern, replacement in _SECRET_PATTERNS:
                message = pattern.sub(replacement, message)
            record.msg = message
            record.args = ()
        except Exception:
            pass
        return True


def setup_logging() -> logging.Logger:
    ensure_directories()
    level_name = get_settings().log_level
    level = getattr(logging, level_name, logging.INFO)

    root_logger = logging.getLogger("bewerbung_assistant")
    if root_logger.handlers:
        return root_logger

    root_logger.setLevel(level)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    redactor = RedactingFilter()

    file_handler = RotatingFileHandler(
        LOGS_DIR / "app.log",
        maxBytes=2 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    file_handler.addFilter(redactor)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.addFilter(redactor)

    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    root_logger.propagate = False
    return root_logger