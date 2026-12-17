from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BASE_DIR / ".env", override=False)

DATA_DIR = Path(os.getenv("APP_DATA_DIR", str(BASE_DIR / "data"))).resolve()
UPLOADS_DIR = DATA_DIR / "uploads"
GENERATED_PDF_DIR = DATA_DIR / "generated_pdfs"
LOGS_DIR = DATA_DIR / "logs"
DB_PATH = DATA_DIR / "bewerbung_assistant.db"

MAX_UPLOAD_SIZE_MB = max(1, int(os.getenv("MAX_UPLOAD_SIZE_MB", "10")))
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024
ALLOWED_UPLOAD_EXTENSIONS = frozenset({".pdf", ".docx", ".txt", ".png", ".jpg", ".jpeg"})

UI_LANGUAGES: dict[str, str] = {
    "de": "Deutsch (CH)",
    "it": "Italiano (CH)",
    "ru": "Русский",
}
DEFAULT_UI_LANGUAGE = "de"

LETTER_LANGUAGES: dict[str, str] = {
    "auto": "auto",
    "de": "Deutsch (CH)",
    "it": "Italiano (CH)",
    "fr": "Français (CH)",
    "en": "English",
}

LANGUAGE_REGIONS: dict[str, str] = {
    "DE": "Deutschschweiz",
    "FR": "Romandie",
    "IT": "Svizzera italiana",
    "RM": "Rumantsch",
}

REGION_NAMES_I18N: dict[str, dict[str, str]] = {
    "DE": {"de": "Deutschschweiz", "it": "Svizzera tedesca", "ru": "Немецкая Швейцария"},
    "FR": {"de": "Romandie (Französisch)", "it": "Svizzera romanda", "ru": "Романдия (франц.)"},
    "IT": {"de": "Svizzera italiana", "it": "Svizzera italiana", "ru": "Итальянская Швейцария"},
    "RM": {"de": "Rumantsch", "it": "Svizzera romancia", "ru": "Ретороманская Швейцария"},
}

# Alle 26 Schweizer Kantone: Code -> (DE-Name, unterstuetzte Sprachregionen)
SWISS_CANTONS: dict[str, tuple[str, tuple[str, ...]]] = {
    "AG": ("Aargau", ("DE",)),
    "AI": ("Appenzell Innerrhoden", ("DE",)),
    "AR": ("Appenzell Ausserrhoden", ("DE",)),
    "BE": ("Bern", ("DE", "FR")),
    "BL": ("Basel-Landschaft", ("DE",)),
    "BS": ("Basel-Stadt", ("DE",)),
    "FR": ("Freiburg", ("FR", "DE")),
    "GE": ("Genf", ("FR",)),
    "GL": ("Glarus", ("DE",)),
    "GR": ("Graubünden", ("DE", "IT", "RM")),
    "JU": ("Jura", ("FR",)),
    "LU": ("Luzern", ("DE",)),
    "NE": ("Neuenburg", ("FR",)),
    "NW": ("Nidwalden", ("DE",)),
    "OW": ("Obwalden", ("DE",)),
    "SG": ("St. Gallen", ("DE",)),
    "SH": ("Schaffhausen", ("DE",)),
    "SO": ("Solothurn", ("DE",)),
    "SZ": ("Schwyz", ("DE",)),
    "TG": ("Thurgau", ("DE",)),
    "TI": ("Tessin", ("IT",)),
    "UR": ("Uri", ("DE",)),
    "VD": ("Waadt", ("FR",)),
    "VS": ("Wallis", ("FR", "DE")),
    "ZG": ("Zug", ("DE",)),
    "ZH": ("Zürich", ("DE",)),
}

CANTON_NAMES_I18N: dict[str, dict[str, str]] = {
    "AG": {"de": "Aargau", "it": "Argovia", "ru": "Аргау"},
    "AI": {"de": "Appenzell Innerrhoden", "it": "Appenzello Interno", "ru": "Аппенцелль-Иннерроден"},
    "AR": {"de": "Appenzell Ausserrhoden", "it": "Appenzello Esterno", "ru": "Аппенцелль-Ауссерроден"},
    "BE": {"de": "Bern", "it": "Berna", "ru": "Берн"},
    "BL": {"de": "Basel-Landschaft", "it": "Basilea Campagna", "ru": "Базель-Ланд"},
    "BS": {"de": "Basel-Stadt", "it": "Basilea Città", "ru": "Базель-Штадт"},
    "FR": {"de": "Freiburg", "it": "Friburgo", "ru": "Фрибур"},
    "GE": {"de": "Genf", "it": "Ginevra", "ru": "Женева"},
    "GL": {"de": "Glarus", "it": "Glarona", "ru": "Гларус"},
    "GR": {"de": "Graubünden", "it": "Grigioni", "ru": "Граубюнден"},
    "JU": {"de": "Jura", "it": "Giura", "ru": "Юра"},
    "LU": {"de": "Luzern", "it": "Lucerna", "ru": "Люцерн"},
    "NE": {"de": "Neuenburg", "it": "Neuchâtel", "ru": "Невшатель"},
    "NW": {"de": "Nidwalden", "it": "Nidvaldo", "ru": "Нидвальден"},
    "OW": {"de": "Obwalden", "it": "Obvaldo", "ru": "Обвальден"},
    "SG": {"de": "St. Gallen", "it": "San Gallo", "ru": "Санкт-Галлен"},
    "SH": {"de": "Schaffhausen", "it": "Sciaffusa", "ru": "Шаффхаузен"},
    "SO": {"de": "Solothurn", "it": "Soletta", "ru": "Золотурн"},
    "SZ": {"de": "Schwyz", "it": "Svitto", "ru": "Швиц"},
    "TG": {"de": "Thurgau", "it": "Turgovia", "ru": "Тургау"},
    "TI": {"de": "Tessin", "it": "Ticino", "ru": "Тичино"},
    "UR": {"de": "Uri", "it": "Uri", "ru": "Ури"},
    "VD": {"de": "Waadt", "it": "Vaud", "ru": "Во"},
    "VS": {"de": "Wallis", "it": "Vallese", "ru": "Вале"},
    "ZG": {"de": "Zug", "it": "Zugo", "ru": "Цуг"},
    "ZH": {"de": "Zürich", "it": "Zurigo", "ru": "Цюрих"},
}

# Beliebte Schweizer Lehrstellen (EFZ / AFC) + benutzerdefinierte Option ("custom")
SWISS_PROFESSIONS: dict[str, dict[str, str]] = {
    "it_app": {
        "de": "Informatiker/in EFZ – Applikationsentwicklung",
        "it": "Informatico/a AFC – Sviluppo di applicazioni",
        "ru": "Информатик EFZ — разработка приложений",
    },
    "it_plat": {
        "de": "Informatiker/in EFZ – Plattformentwicklung",
        "it": "Informatico/a AFC – Sviluppo di piattaforme",
        "ru": "Информатик EFZ — разработка платформ",
    },
    "elektro_inst": {
        "de": "Elektroinstallateur/in EFZ",
        "it": "Installatore/trice elettricista AFC",
        "ru": "Электромонтажник EFZ",
    },
    "montage_elektro": {
        "de": "Montage-Elektriker/in EFZ",
        "it": "Elettricista di montaggio AFC",
        "ru": "Монтажник-электрик EFZ",
    },
    "automatiker": {
        "de": "Automatiker/in EFZ",
        "it": "Operatore/trice in automazione AFC",
        "ru": "Специалист по автоматизации EFZ",
    },
    "mediamatiker": {
        "de": "Mediamatiker/in EFZ",
        "it": "Mediamatico/a AFC",
        "ru": "Медиаматик EFZ",
    },
    "kaufmann": {
        "de": "Kaufmann/Kauffrau EFZ",
        "it": "Impiegato/a di commercio AFC",
        "ru": "Специалист по коммерции (KV) EFZ",
    },
    "polymechaniker": {
        "de": "Polymechaniker/in EFZ",
        "it": "Polimeccanico/a AFC",
        "ru": "Полимеханик EFZ",
    },
    "logistiker": {
        "de": "Logistiker/in EFZ",
        "it": "Logistico/a AFC",
        "ru": "Логист EFZ",
    },
    "detailhandel": {
        "de": "Detailhandelsfachmann/-frau EFZ",
        "it": "Impiegato/a del commercio al dettaglio AFC",
        "ru": "Специалист розничной торговли EFZ",
    },
    "fage": {
        "de": "Fachmann/-frau Gesundheit EFZ",
        "it": "Operatore/trice sociosanitario/a AFC",
        "ru": "Специалист по здравоохранению (FaGe) EFZ",
    },
    "custom": {
        "de": "Eigene Lehrstelle eingeben…",
        "it": "Inserisci un altro apprendistato…",
        "ru": "Ввести свою профессию…",
    },
}
DEFAULT_PROFESSION_CODE = "it_app"

# Kompatibilitaet fuer bisherige Module
TARGET_SPECIALIZATIONS: tuple[str, ...] = (
    "Applikationsentwicklung",
    "Plattformentwicklung",
)

TARGET_PROFESSIONS: dict[str, str] = {
    "Applikationsentwicklung": SWISS_PROFESSIONS["it_app"]["de"],
    "Plattformentwicklung": SWISS_PROFESSIONS["it_plat"]["de"],
}


def get_canton_label(code: str, lang: str = DEFAULT_UI_LANGUAGE) -> str:
    if not code:
        return ""
    names = CANTON_NAMES_I18N.get(code)
    if not names:
        return code
    return f"{code} – {names.get(lang, names['de'])}"


def get_region_label(code: str, lang: str = DEFAULT_UI_LANGUAGE) -> str:
    names = REGION_NAMES_I18N.get(code)
    if not names:
        return code
    return names.get(lang, names["de"])


def get_profession_label(code: str, lang: str = DEFAULT_UI_LANGUAGE, custom_name: str = "") -> str:
    if code == "custom" and custom_name.strip():
        return custom_name.strip()
    entry = SWISS_PROFESSIONS.get(code, SWISS_PROFESSIONS[DEFAULT_PROFESSION_CODE])
    return entry.get(lang, entry["de"])


@dataclass(frozen=True)
class RuntimeSettings:
    openai_api_key: str
    openai_model: str
    search_api_provider: str
    search_api_key: str
    google_cse_cx: str
    gmail_credentials_path: str
    gmail_token_path: str
    log_level: str


def get_settings() -> RuntimeSettings:
    """Liest aktuelle Umgebungsvariablen ohne Caching von Geheimnissen."""
    load_dotenv(dotenv_path=BASE_DIR / ".env", override=False)
    return RuntimeSettings(
        openai_api_key=os.getenv("OPENAI_API_KEY", "").strip(),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4o").strip(),
        search_api_provider=os.getenv("SEARCH_API_PROVIDER", "brave").strip().lower(),
        search_api_key=os.getenv("SEARCH_API_KEY", "").strip(),
        google_cse_cx=os.getenv("GOOGLE_CSE_CX", "").strip(),
        gmail_credentials_path=os.getenv("GMAIL_CREDENTIALS_PATH", "./secrets/gmail_credentials.json").strip(),
        gmail_token_path=os.getenv("GMAIL_TOKEN_PATH", "./secrets/gmail_token.json").strip(),
        log_level=os.getenv("LOG_LEVEL", "INFO").strip().upper(),
    )


def ensure_directories() -> None:
    """Erstellt alle lokalen Datenverzeichnisse mit restriktiven Rechten (POSIX)."""
    for directory in (DATA_DIR, UPLOADS_DIR, GENERATED_PDF_DIR, LOGS_DIR):
        directory.mkdir(parents=True, exist_ok=True)
        try:
            os.chmod(directory, 0o700)
        except OSError:
            pass