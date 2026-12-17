from __future__ import annotations

import csv
import io
import json
import re
from typing import Any

from database.repositories import ProfessionCatalogRepository

_SLUG_RE = re.compile(r"[^a-z0-9]+")

# Verifizierter Schweizer Starter-Katalog (EFZ/AFC, EBA/CFP und ausgewaehlte APF/BP-Weiterbildungen)
SEED_PROFESSIONS: list[dict[str, str]] = [
    # --- Informatik / IT / Digital / Medien ---
    {
        "code": "inf_app",
        "level": "EFZ/AFC",
        "title_de": "Informatiker/in EFZ – Applikationsentwicklung",
        "title_it": "Informatico/a AFC – Sviluppo di applicazioni",
        "title_ru": "Информатика — разработка программ и приложений",
        "keywords": "software coding programmierung web app python java",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "inf_plat",
        "level": "EFZ/AFC",
        "title_de": "Informatiker/in EFZ – Plattformentwicklung",
        "title_it": "Informatico/a AFC – Gestione di infrastrutture",
        "title_ru": "Информатика — инфраструктура, серверы и сети",
        "keywords": "netzwerk server cloud linux sistemi reti systemtechnik",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "ict_fach",
        "level": "EFZ/AFC",
        "title_de": "ICT-Fachmann/-frau EFZ",
        "title_it": "Operatore/trice informatico/a AFC",
        "title_ru": "Информатика — ИТ-поддержка и эксплуатация систем",
        "keywords": "support helpdesk hardware it ict firewall",
        "official_url": "https://www.orientamento.ch/it/professioni/operatore-trice-informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "dig_bus",
        "level": "EFZ/AFC",
        "title_de": "Entwickler/in digitales Business EFZ",
        "title_it": "Sviluppatore/trice business digitale AFC",
        "title_ru": "Информатика — цифровой бизнес и автоматизация процессов",
        "keywords": "digital business analyse prozesse daten",
        "official_url": "https://www.orientamento.ch/it/professioni/sviluppatore-trice-business-digitale-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "geb_inf_plan",
        "level": "EFZ/AFC",
        "title_de": "Gebäudeinformatiker/in EFZ – Planung",
        "title_it": "Informatico/a degli edifici AFC – Progettazione",
        "title_ru": "Информатика зданий — проектирование систем",
        "keywords": "smart home gebäudeplanung netzwerke sicherheit",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-degli-edifici-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "geb_inf_auto",
        "level": "EFZ/AFC",
        "title_de": "Gebäudeinformatiker/in EFZ – Gebäudeautomation / Domotik",
        "title_it": "Informatico/a degli edifici AFC – Automazione / Domotica",
        "title_ru": "Информатика зданий — автоматизация и умный дом",
        "keywords": "domotica smart home automation steuerung",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-degli-edifici-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "mediamatiker",
        "level": "EFZ/AFC",
        "title_de": "Mediamatiker/in EFZ",
        "title_it": "Mediamatico/a AFC",
        "title_ru": "Медиаматика — дизайн, медиа и веб",
        "keywords": "web design video marketing foto social media",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "imd",
        "level": "EFZ/AFC",
        "title_de": "Interactive Media Designer EFZ",
        "title_it": "Interactive Media Designer AFC",
        "title_ru": "Интерактивный медиа-дизайнер (UI/UX, веб)",
        "keywords": "ui ux web frontend animation grafik",
        "official_url": "",
        "source": "seed",
    },
    # --- Weiterbildungen Informatik (klar als APF/BP markiert!) ---
    {
        "code": "cyber_apf",
        "level": "BP/APF",
        "title_de": "Cyber Security Specialist BP",
        "title_it": "Cyber Security Specialist APF",
        "title_ru": "Информатика — кибербезопасность (после обучения)",
        "keywords": "cybersecurity sicurezza informatica pentest it-sicherheit",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "ict_app_apf",
        "level": "BP/APF",
        "title_de": "ICT-Application Development Specialist BP",
        "title_it": "ICT-Application Development Specialist APF",
        "title_ru": "Информатика — старший разработчик приложений (после обучения)",
        "keywords": "software developer applikationsentwicklung",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "ict_plat_apf",
        "level": "BP/APF",
        "title_de": "ICT-Platform Development Specialist BP",
        "title_it": "ICT-Platform Development Specialist APF",
        "title_ru": "Информатика — архитектор платформ/инфраструктуры (после обучения)",
        "keywords": "platform devops infrastructure cloud",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "ai_bus_apf",
        "level": "BP/APF",
        "title_de": "AI Business Specialist BP",
        "title_it": "AI Business Specialist APF",
        "title_ru": "Информатика — ИИ для бизнеса (после обучения)",
        "keywords": "ai ki artificial intelligence intelligenza artificiale",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "wirtsch_inf_apf",
        "level": "BP/APF",
        "title_de": "Wirtschaftsinformatiker/in BP",
        "title_it": "Informatico/a di gestione APF",
        "title_ru": "Информатика — бизнес-информатика (после обучения)",
        "keywords": "wirtschaftsinformatik gestione erp",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    {
        "code": "dig_collab_apf",
        "level": "BP/APF",
        "title_de": "Digital Collaboration Specialist BP",
        "title_it": "Digital Collaboration Specialist APF",
        "title_ru": "Информатика — цифровая коллаборация (после обучения)",
        "keywords": "collaboration microsoft 365 cloud",
        "official_url": "https://www.orientamento.ch/it/professioni/informatico-a-afc",
        "source": "orientamento.ch",
    },
    # --- Elektro / Technik / Automation / Mechanik ---
    {
        "code": "elektro_inst",
        "level": "EFZ/AFC",
        "title_de": "Elektroinstallateur/in EFZ",
        "title_it": "Installatore/trice elettricista AFC",
        "title_ru": "Электромонтажник",
        "keywords": "elektrik elektro elettricista strom",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "montage_elektro",
        "level": "EFZ/AFC",
        "title_de": "Montage-Elektriker/in EFZ",
        "title_it": "Elettricista di montaggio AFC",
        "title_ru": "Монтажник-электрик",
        "keywords": "elektrik montage elettricista",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "elektroplaner",
        "level": "EFZ/AFC",
        "title_de": "Elektroplaner/in EFZ",
        "title_it": "Pianificatore/trice elettricista AFC",
        "title_ru": "Инженер-проектировщик электрики",
        "keywords": "cad planung elektro pianificatore",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "netzelektriker",
        "level": "EFZ/AFC",
        "title_de": "Netzelektriker/in EFZ",
        "title_it": "Elettricista di rete AFC",
        "title_ru": "Электрик энергосетей и телекоммуникаций",
        "keywords": "netz energie telecom",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "elektroniker",
        "level": "EFZ/AFC",
        "title_de": "Elektroniker/in EFZ",
        "title_it": "Elettronico/a AFC",
        "title_ru": "Электроник (платы, микроконтроллеры)",
        "keywords": "hardware elektronik platine embedded",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "multimediaelektroniker",
        "level": "EFZ/AFC",
        "title_de": "Multimediaelektroniker/in EFZ",
        "title_it": "Elettronico/a multimediale AFC",
        "title_ru": "Мультимедиа-электроник (аудио, видео, сети)",
        "keywords": "audio video netzwerk tv",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "automatiker",
        "level": "EFZ/AFC",
        "title_de": "Automatiker/in EFZ",
        "title_it": "Operatore/trice in automazione AFC",
        "title_ru": "Специалист по автоматизации",
        "keywords": "plc sps robotik automazione",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "automationsmonteur",
        "level": "EFZ/AFC",
        "title_de": "Automationsmonteur/in EFZ",
        "title_it": "Montatore/trice in automazione AFC",
        "title_ru": "Монтажник систем автоматизации",
        "keywords": "schaltschrank montage automazione",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "polymechaniker",
        "level": "EFZ/AFC",
        "title_de": "Polymechaniker/in EFZ",
        "title_it": "Polimeccanico/a AFC",
        "title_ru": "Полимеханик (ЧПУ / металлообработка)",
        "keywords": "cnc mechanik metall polimeccanico",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "produktionsmechaniker",
        "level": "EFZ/AFC",
        "title_de": "Produktionsmechaniker/in EFZ",
        "title_it": "Meccanico/a di produzione AFC",
        "title_ru": "Механик производства",
        "keywords": "fertigung cnc metall",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "konstrukteur",
        "level": "EFZ/AFC",
        "title_de": "Konstrukteur/in EFZ",
        "title_it": "Progettista meccanico/a AFC",
        "title_ru": "Инженер-конструктор (CAD)",
        "keywords": "cad 3d konstruktion progettista",
        "official_url": "",
        "source": "seed",
    },
    # --- Gebäudetechnik ---
    {
        "code": "heizungsinstallateur",
        "level": "EFZ/AFC",
        "title_de": "Heizungsinstallateur/in EFZ",
        "title_it": "Installatore/trice di riscaldamento AFC",
        "title_ru": "Монтажник систем отопления",
        "keywords": "heizung waerme riscaldamento",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "sanitaerinstallateur",
        "level": "EFZ/AFC",
        "title_de": "Sanitärinstallateur/in EFZ",
        "title_it": "Installatore/trice sanitario/a AFC",
        "title_ru": "Сантехник / монтажник санитарных систем",
        "keywords": "sanitaer wasser idraulico",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "lueftungsanlagenbauer",
        "level": "EFZ/AFC",
        "title_de": "Lüftungsanlagenbauer/in EFZ",
        "title_it": "Costruttore/trice d'impianti di ventilazione AFC",
        "title_ru": "Монтажник систем вентиляции",
        "keywords": "klima lueftung ventilazione",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "kaeltesystemmonteur",
        "level": "EFZ/AFC",
        "title_de": "Kältesystem-Monteur/in EFZ",
        "title_it": "Montatore/trice di impianti di refrigerazione AFC",
        "title_ru": "Монтажник холодильных систем",
        "keywords": "kaelte klima refrigerazione",
        "official_url": "",
        "source": "seed",
    },
    # --- Wirtschaft / Büro / Handel / Logistik ---
    {
        "code": "kaufmann",
        "level": "EFZ/AFC",
        "title_de": "Kaufmann/Kauffrau EFZ",
        "title_it": "Impiegato/a di commercio AFC",
        "title_ru": "Коммерция / офисный специалист (KV)",
        "keywords": "kv bank buero finanzen commercio",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "bueroassistent",
        "level": "EBA/CFP",
        "title_de": "Büroassistent/in EBA",
        "title_it": "Addetto/a di ufficio CFP",
        "title_ru": "Ассистент офиса",
        "keywords": "buero administration ufficio",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "detailhandel",
        "level": "EFZ/AFC",
        "title_de": "Detailhandelsfachmann/-frau EFZ",
        "title_it": "Impiegato/a del commercio al dettaglio AFC",
        "title_ru": "Специалист розничной торговли / продажи",
        "keywords": "verkauf handel negozio vendita",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "detailhandel_eba",
        "level": "EBA/CFP",
        "title_de": "Detailhandelsassistent/in EBA",
        "title_it": "Assistente del commercio al dettaglio CFP",
        "title_ru": "Помощник в розничной торговле",
        "keywords": "verkauf negozio vendita",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "logistiker",
        "level": "EFZ/AFC",
        "title_de": "Logistiker/in EFZ",
        "title_it": "Logistico/a AFC",
        "title_ru": "Логист / склад и дистрибуция",
        "keywords": "lager transport distribution logistica",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "logistiker_eba",
        "level": "EBA/CFP",
        "title_de": "Logistiker/in EBA",
        "title_it": "Addetto/a alla logistica CFP",
        "title_ru": "Помощник логиста",
        "keywords": "lager logistica",
        "official_url": "",
        "source": "seed",
    },
    # --- Bau / Architektur / Handwerk ---
    {
        "code": "zeichner_arch",
        "level": "EFZ/AFC",
        "title_de": "Zeichner/in EFZ Architektur",
        "title_it": "Disegnatore/trice AFC architettura",
        "title_ru": "Чертёжник / проектировщик архитектуры",
        "keywords": "architektur cad bau disegnatore",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "zeichner_ing",
        "level": "EFZ/AFC",
        "title_de": "Zeichner/in EFZ Ingenieurbau",
        "title_it": "Disegnatore/trice AFC genio civile",
        "title_ru": "Чертёжник / гражданское строительство",
        "keywords": "bau cad genio civile",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "maurer",
        "level": "EFZ/AFC",
        "title_de": "Maurer/in EFZ",
        "title_it": "Muratore/trice AFC",
        "title_ru": "Каменщик / строитель",
        "keywords": "bau beton muratore",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "schreiner",
        "level": "EFZ/AFC",
        "title_de": "Schreiner/in EFZ",
        "title_it": "Falegname AFC",
        "title_ru": "Столяр / мебельщик",
        "keywords": "holz möbel falegname",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "zimmermann",
        "level": "EFZ/AFC",
        "title_de": "Zimmermann/Zimmerin EFZ",
        "title_it": "Carpentiere/a AFC",
        "title_ru": "Плотник / деревянное строительство",
        "keywords": "holz dach bau carpentiere",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "maler",
        "level": "EFZ/AFC",
        "title_de": "Maler/in EFZ",
        "title_it": "Pittore/trice AFC",
        "title_ru": "Маляр / отделочник",
        "keywords": "farbe renovation pittore",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "metallbauer",
        "level": "EFZ/AFC",
        "title_de": "Metallbauer/in EFZ",
        "title_it": "Metalcostruttore/trice AFC",
        "title_ru": "Металлоконструктор / сварщик",
        "keywords": "stahl metall schweissen metalcostruttore",
        "official_url": "",
        "source": "seed",
    },
    # --- Fahrzeuge / Verkehr ---
    {
        "code": "auto_mechatroniker",
        "level": "EFZ/AFC",
        "title_de": "Automobil-Mechatroniker/in EFZ",
        "title_it": "Meccatronico/a d'automobili AFC",
        "title_ru": "Автомехатроник",
        "keywords": "auto kfz motor meccatronico",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "auto_fachmann",
        "level": "EFZ/AFC",
        "title_de": "Automobil-Fachmann/-frau EFZ",
        "title_it": "Meccanico/a di manutenzione per automobili AFC",
        "title_ru": "Автомеханик по обслуживанию",
        "keywords": "auto kfz werkstatt meccanico",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "strassentransport",
        "level": "EFZ/AFC",
        "title_de": "Strassentransportfachmann/-frau EFZ",
        "title_it": "Autista di veicoli pesanti AFC",
        "title_ru": "Водитель грузового транспорта",
        "keywords": "lkw fahren transport autista",
        "official_url": "",
        "source": "seed",
    },
    # --- Gesundheit / Soziales / Labor ---
    {
        "code": "fage",
        "level": "EFZ/AFC",
        "title_de": "Fachmann/-frau Gesundheit EFZ",
        "title_it": "Operatore/trice sociosanitario/a AFC",
        "title_ru": "Специалист по здравоохранению (FaGe)",
        "keywords": "spital pflege medizin gesundheit os",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "fabe",
        "level": "EFZ/AFC",
        "title_de": "Fachmann/-frau Betreuung EFZ",
        "title_it": "Operatore/trice socioassistenziale AFC",
        "title_ru": "Социальный работник / уход (FaBe)",
        "keywords": "kita betreuung soziales osa",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "mpa",
        "level": "EFZ/AFC",
        "title_de": "Medizinische/r Praxisassistent/in EFZ",
        "title_it": "Assistente di studio medico AFC",
        "title_ru": "Ассистент врачебной практики",
        "keywords": "arztpraxis medizin mpa",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "dentalassistent",
        "level": "EFZ/AFC",
        "title_de": "Dentalassistent/in EFZ",
        "title_it": "Assistente dentale AFC",
        "title_ru": "Ассистент стоматолога",
        "keywords": "zahnarzt dental dentale",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "laborant_chemie",
        "level": "EFZ/AFC",
        "title_de": "Laborant/in EFZ Chemie",
        "title_it": "Laboratorista AFC chimica",
        "title_ru": "Лаборант (химия)",
        "keywords": "chemie pharma labor",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "laborant_bio",
        "level": "EFZ/AFC",
        "title_de": "Laborant/in EFZ Biologie",
        "title_it": "Laboratorista AFC biologia",
        "title_ru": "Лаборант (биология)",
        "keywords": "biologie pharma labor",
        "official_url": "",
        "source": "seed",
    },
    # --- Gastro / Design ---
    {
        "code": "koch",
        "level": "EFZ/AFC",
        "title_de": "Koch/Köchin EFZ",
        "title_it": "Cuoco/a AFC",
        "title_ru": "Повар",
        "keywords": "kueche gastro restaurant cuoco",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "restaurantfachmann",
        "level": "EFZ/AFC",
        "title_de": "Restaurantfachmann/-frau EFZ",
        "title_it": "Impiegato/a di ristorazione AFC",
        "title_ru": "Специалист ресторанного сервиса",
        "keywords": "gastro service restaurant",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "hotelfachmann",
        "level": "EFZ/AFC",
        "title_de": "Hotelfachmann/-frau EFZ",
        "title_it": "Impiegato/a d'albergo AFC",
        "title_ru": "Специалист гостиничного дела",
        "keywords": "hotel rezeption albergo",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "grafiker",
        "level": "EFZ/AFC",
        "title_de": "Grafiker/in EFZ",
        "title_it": "Grafico/a AFC",
        "title_ru": "Графический дизайнер",
        "keywords": "design layout grafik grafico",
        "official_url": "",
        "source": "seed",
    },
    {
        "code": "polydesigner",
        "level": "EFZ/AFC",
        "title_de": "Polydesigner/in 3D EFZ",
        "title_it": "Polidesigner 3D AFC",
        "title_ru": "3D-полидизайнер",
        "keywords": "3d design display ausstellung",
        "official_url": "",
        "source": "seed",
    },
]

COMMON_SKILLS: list[str] = [
    "Python",
    "C++",
    "Java",
    "JavaScript",
    "TypeScript",
    "HTML / CSS",
    "SQL / PostgreSQL",
    "Git / GitHub",
    "Linux",
    "Windows Administration",
    "Docker",
    "Netzwerktechnik (TCP/IP, DNS)",
    "IT-Sicherheit / Cybersecurity Grundlagen",
    "React / Next.js",
    "Node.js",
    "VS Code",
    "Microsoft Office",
    "AutoCAD",
    "Teamarbeit",
    "Zuverlässigkeit",
    "Schnelle Auffassungsgabe",
    "Analytisches Denken",
    "Selbstständige Arbeitsweise",
    "Kommunikationsfähigkeit",
]


def ensure_seed_loaded() -> None:
    repo = ProfessionCatalogRepository()
    repo.upsert_many(SEED_PROFESSIONS, overwrite=False)


def format_profession_option(row: dict[str, Any], lang: str = "de") -> str:
    """Baut einen suchbaren Text mit aktiver Sprache + CH-Bezeichnung + Abschluss."""
    title_de = (row.get("title_de") or "").strip()
    title_it = (row.get("title_it") or "").strip()
    title_ru = (row.get("title_ru") or "").strip()
    level = (row.get("level") or "EFZ/AFC").strip()

    if lang == "ru":
        primary = title_ru or title_de
        parts = [primary]
        if title_it and title_it != primary:
            parts.append(title_it)
        if title_de and title_de != primary:
            parts.append(title_de)
    elif lang == "it":
        primary = title_it or title_de
        parts = [primary]
        if title_de and title_de != primary:
            parts.append(title_de)
    else:
        primary = title_de
        parts = [primary]
        if title_it and title_it != primary:
            parts.append(title_it)

    return f"{' · '.join(parts)} [{level}]"


def build_profession_picker_data(lang: str = "de") -> tuple[list[str], dict[str, dict[str, Any]]]:
    ensure_seed_loaded()
    rows = ProfessionCatalogRepository().list_all()
    options: list[str] = []
    label_to_row: dict[str, dict[str, Any]] = {}
    for row in rows:
        label = format_profession_option(row, lang)
        if label not in label_to_row:
            options.append(label)
            label_to_row[label] = row
    return options, label_to_row


def resolve_selection(selected_label: str, label_to_row: dict[str, dict[str, Any]]) -> tuple[str, str]:
    """Gibt (code, anzeigetext) fuer Katalogtreffer oder frei eingegebene Berufe zurueck."""
    cleaned = selected_label.strip()
    matched = label_to_row.get(cleaned)
    if matched:
        return str(matched["code"]), cleaned
    return "custom", cleaned


def _make_slug(text: str) -> str:
    slug = _SLUG_RE.sub("_", text.lower()).strip("_")
    return slug[:60] if slug else "custom_profession"


def import_catalog_from_bytes(content: bytes, filename: str) -> int:
    """Importiert eine CSV- oder JSON-Liste (z. B. Export aus SDBB/SBFI) in SQLite."""
    ext = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
    text = content.decode("utf-8-sig")
    parsed_rows: list[dict[str, str]] = []

    if ext == "json":
        payload = json.loads(text)
        if not isinstance(payload, list):
            raise ValueError("JSON muss eine Liste von Objekten sein.")
        for item in payload:
            if not isinstance(item, dict):
                continue
            title_de = str(item.get("title_de") or item.get("de") or item.get("name") or "").strip()
            if not title_de:
                continue
            code = str(item.get("code") or _make_slug(title_de)).strip()
            parsed_rows.append(
                {
                    "code": code,
                    "level": str(item.get("level") or "EFZ/AFC").strip(),
                    "title_de": title_de,
                    "title_it": str(item.get("title_it") or item.get("it") or "").strip(),
                    "title_ru": str(item.get("title_ru") or item.get("ru") or "").strip(),
                    "keywords": str(item.get("keywords") or "").strip(),
                    "official_url": str(item.get("official_url") or item.get("url") or "").strip(),
                    "source": "user_import_json",
                }
            )
    elif ext == "csv":
        sample = text[:2048]
        dialect = csv.Sniffer().sniff(sample, delimiters=",;") if (";" in sample or "," in sample) else csv.excel
        reader = csv.DictReader(io.StringIO(text), dialect=dialect)
        for item in reader:
            title_de = str(item.get("title_de") or item.get("de") or item.get("name") or "").strip()
            if not title_de:
                continue
            code = str(item.get("code") or _make_slug(title_de)).strip()
            parsed_rows.append(
                {
                    "code": code,
                    "level": str(item.get("level") or "EFZ/AFC").strip(),
                    "title_de": title_de,
                    "title_it": str(item.get("title_it") or item.get("it") or "").strip(),
                    "title_ru": str(item.get("title_ru") or item.get("ru") or "").strip(),
                    "keywords": str(item.get("keywords") or "").strip(),
                    "official_url": str(item.get("official_url") or item.get("url") or "").strip(),
                    "source": "user_import_csv",
                }
            )
    else:
        raise ValueError("Nur .csv oder .json Dateien werden unterstützt.")

    if not parsed_rows:
        raise ValueError("Keine gültigen Berufseinträge gefunden (Spalte 'title_de', 'de' oder 'name' erwartet).")

    return ProfessionCatalogRepository().upsert_many(parsed_rows, overwrite=True)