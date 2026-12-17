from __future__ import annotations

from config.settings import DEFAULT_UI_LANGUAGE, UI_LANGUAGES

NAV_KEYS: tuple[str, ...] = (
    "dashboard",
    "profile",
    "documents",
    "search",
    "letters",
    "applications",
    "settings",
)

TRANSLATIONS: dict[str, dict[str, str]] = {
    "de": {
        "app.page_title": "AI Bewerbung Assistant — Schweiz",
        "app.sidebar_subtitle": "Lehrstellen · Schweiz",
        "app.lang_label": "Sprache / Lingua / Язык",
        "app.profession_label": "Ziel-Lehrstelle",
        "app.custom_profession_label": "Eigene Berufsbezeichnung",
        "app.custom_profession_placeholder": "z. B. Zeichner/in EFZ Architektur",
        "app.sidebar_footer": "Lokaler Modus · revDSG-orientiert",
        "nav.dashboard": "Dashboard",
        "nav.profile": "Mein Profil",
        "nav.documents": "Dokumente",
        "nav.search": "Firmensuche",
        "nav.letters": "Motivationsschreiben",
        "nav.applications": "Bewerbungen",
        "nav.settings": "Einstellungen",
        "dashboard.title": "Dashboard",
        "dashboard.active_target": "Aktive Ziel-Lehrstelle: **{profession}**",
        "dashboard.companies": "Gefundene Firmen",
        "dashboard.letters": "Vorbereitete Schreiben",
        "dashboard.awaiting": "Wartet auf Bestätigung",
        "dashboard.sent": "Gesendete Bewerbungen",
        "dashboard.documents": "Dokumente im Tresor",
        "dashboard.responses": "Antworten erhalten",
        "dashboard.interviews": "Vorstellungsgespräche",
        "dashboard.rejected": "Absagen",
        "dashboard.preview_notice": (
            "Das vollständige Analyse-Dashboard mit Verlauf, Filterung und direktem "
            "Zugriff auf jedes Motivationsschreiben folgt in **Etappe 7**."
        ),
        "stage.search_title": "Firmensuche",
        "stage.search_label": "Etappe 4",
        "stage.search_details": (
            "Live-Suche nach Lehrstellen für **{profession}** mit Kantons- und Sprachregionsfilter."
        ),
        "stage.letters_title": "Motivationsschreiben",
        "stage.letters_label": "Etappen 3 & 5",
        "stage.letters_details": (
            "KI-Generierung (nur belegte Profildaten, passend zu **{profession}**) inkl. PDF-Export via ReportLab."
        ),
        "stage.applications_title": "Bewerbungen",
        "stage.applications_label": "Etappe 6",
        "stage.applications_details": (
            "Gmail-API-Versand, Playwright-Portalassistent (ohne CAPTCHA-Umgehung) und verpflichtende Endkontrolle."
        ),
        # Profile
        "profile.title": "Mein Profil",
        "profile.caption": (
            "Alle Angaben werden lokal in SQLite gespeichert und bilden die einzige "
            "Faktenbasis für deine individuellen Motivationsschreiben."
        ),
        "profile.active_profession": "Aktuelle Ziel-Lehrstelle: **{profession}** (links in der Seitenleiste änderbar)",
        "profile.tab_main": "Persönliche Daten & Basis-Schreiben",
        "profile.tab_grades": "Schulzeugnis-Noten",
        "profile.tab_certs": "Zertifikate & Diplome",
        "profile.tab_skills": "Fähigkeiten & Sprachen",
        "profile.sec_contact": "Kontaktdaten",
        "profile.full_name": "Vor- und Nachname",
        "profile.street": "Strasse und Hausnummer",
        "profile.postal_code": "PLZ (4 Ziffern)",
        "profile.city": "Ort",
        "profile.canton": "Kanton",
        "profile.choose_option": "Bitte wählen…",
        "profile.email": "E-Mail-Adresse",
        "profile.phone": "Telefonnummer",
        "profile.birth_date": "Geburtsdatum",
        "profile.nationality": "Staatsangehörigkeit",
        "profile.languages": "Sprachen (kommagetrennt, z. B. Deutsch B1, Italienisch B2)",
        "profile.sec_links": "Links & Online-Profile (optional)",
        "profile.github": "GitHub URL",
        "profile.linkedin": "LinkedIn URL",
        "profile.portfolio": "Portfolio / Website",
        "profile.sec_experience": "Erfahrung, Interessen & Berufsziel",
        "profile.experience": "Praktische Erfahrung, Projekte & Schnupperlehren",
        "profile.experience_help": "Nur reale Erfahrungen angeben – die KI darf keine neuen Fakten erfinden.",
        "profile.interests": "Interessen (Beruf & Freizeit)",
        "profile.career_goal": "Warum diese Lehre? (Berufsziel)",
        "profile.sec_base_letter": "Basis-Motivationsschreiben",
        "profile.base_letter": "Dein persönliches Ausgangsschreiben (Stilvorlage für die KI)",
        "profile.base_letter_help": "Du kannst den Text hier direkt bearbeiten oder unter 'Dokumente' aus einer PDF/DOCX übernehmen.",
        "profile.save_btn": "Profil speichern",
        "profile.saved_ok": "Profil wurde lokal gespeichert.",
        "profile.validation_error": "Validierungsfehler ({field}): {msg}",
        "profile.sec_grades": "Schulnoten erfassen (Schweizer Skala 1.0 – 6.0)",
        "profile.grade_period": "Zeugnis / Semester (z. B. 2025/2026, 2. Semester)",
        "profile.grade_subject": "Fach (z. B. Mathematik)",
        "profile.grade_value": "Note",
        "profile.grade_notes": "Bemerkung (optional)",
        "profile.grade_add_btn": "Note hinzufügen",
        "profile.grade_saved_ok": "Note gespeichert.",
        "profile.grade_empty": "Noch keine Noten erfasst.",
        "profile.grade_avg": "Gesamtdurchschnitt (erfasste Noten)",
        "profile.delete_btn": "Löschen",
        "profile.check_input": "Bitte Eingaben prüfen: {msg}",
        "profile.sec_certs": "Zertifikate, Diplome & Schnupperlehrberichte",
        "profile.cert_no_file": "Keine Datei verknüpft",
        "profile.cert_title": "Titel (z. B. Multicheck, Sicherheitskurs)",
        "profile.cert_issuer": "Aussteller / Organisation",
        "profile.cert_date": "Ausstellungsdatum (z. B. 2026-10-20)",
        "profile.cert_link_doc": "Hochgeladenes Dokument verknüpfen (optional)",
        "profile.cert_desc": "Kurzbeschreibung (nur belegbare Inhalte)",
        "profile.cert_add_btn": "Zertifikat hinzufügen",
        "profile.cert_saved_ok": "Zertifikat hinzugefügt.",
        "profile.cert_empty": "Noch keine Zertifikate erfasst.",
        "profile.cert_no_date": "ohne Datum",
        "profile.cert_issuer_label": "Aussteller",
        "profile.cert_desc_label": "Beschreibung",
        "profile.cert_file_label": "Verknüpfte Datei",
        "profile.cert_delete_btn": "Eintrag löschen",
        "profile.sec_skills": "Fähigkeiten, Tools & Kompetenzen",
        "profile.skill_cat": "Kategorie",
        "profile.skill_name": "Fähigkeit / Tool (z. B. Python, Linux, Teamarbeit)",
        "profile.skill_level": "Niveau",
        "profile.skill_notes": "Nachweis / Kontext (optional, z. B. Schulprojekt)",
        "profile.skill_add_btn": "Fähigkeit hinzufügen",
        "profile.skill_saved_ok": "Fähigkeit gespeichert.",
        "profile.skill_empty": "Noch keine Fähigkeiten erfasst.",
        # Documents
        "docs.title": "Dokumente",
        "docs.caption": (
            "Alle Dateien werden ausschliesslich lokal gespeichert. "
            "Erlaubte Formate: {formats} (max. {max_mb} MB)."
        ),
        "docs.sec_upload": "Neues Dokument hochladen",
        "docs.file_label": "Datei auswählen",
        "docs.type_label": "Dokumenttyp",
        "docs.default_attach": "Standardmässig an jede Bewerbung anhängen",
        "docs.upload_btn": "Hochladen & Text auslesen",
        "docs.warn_select_file": "Bitte zuerst eine Datei auswählen.",
        "docs.warn_duplicate": "Diese Datei existiert bereits als '{name}' (identische SHA-256-Prüfsumme).",
        "docs.saved_ok": "Dokument '{name}' wurde lokal gespeichert.",
        "docs.save_error": "Fehler beim Speichern des Dokuments: {err}",
        "docs.sec_list": "Gespeicherte Dokumente",
        "docs.empty": "Noch keine Dokumente hochgeladen.",
        "docs.uploaded_at": "Hochgeladen",
        "docs.active_ai": "Aktiv für KI-Kontext",
        "docs.default_attach_short": "Standard-Anhang",
        "docs.save_flags_btn": "Einstellungen speichern",
        "docs.flags_saved_ok": "Gespeichert.",
        "docs.download_btn": "Herunterladen",
        "docs.missing_file": "Lokale Datei fehlt auf dem Datenträger.",
        "docs.invalid_path": "Ungültiger Dateipfad.",
        "docs.use_as_base_btn": "Als Basis-Motivationsschreiben übernehmen",
        "docs.used_as_base_ok": "Text wurde in 'Mein Profil' übernommen.",
        "docs.delete_btn": "Dokument löschen",
        "docs.deleted_ok": "Dokument und Datei wurden gelöscht.",
        "docs.preview_label": "Ausgelesener Text (Vorschau)",
        # Settings
        "settings.title": "Einstellungen",
        "settings.active_setup": "Aktuelle Auswahl",
        "settings.current_ui_lang": "Oberflächensprache",
        "settings.current_profession": "Ziel-Lehrstelle",
        "settings.active_setup_hint": "Sprache und Ziel-Lehrstelle kannst du jederzeit in der linken Seitenleiste umstellen.",
        "settings.sec_api": "API- & Integrationsstatus (aus Umgebungsvariablen)",
        "settings.api_caption": "API-Schlüssel werden niemals im Klartext in der Datenbank gespeichert.",
        "settings.openai_key": "KI-API Key",
        "settings.openai_model": "KI-Modell",
        "settings.search_provider": "Such-Provider",
        "settings.search_key": "Such-API Key",
        "settings.gmail_creds": "Gmail OAuth Credentials",
        "settings.configured": "Konfiguriert",
        "settings.not_set": "Nicht gesetzt",
        "settings.found": "Gefunden",
        "settings.not_found": "Noch nicht hinterlegt",
        "settings.sec_privacy": "Datenschutz (revDSG) & Standardfilter",
        "settings.default_canton": "Standard-Kanton",
        "settings.all_cantons": "Alle Kantone",
        "settings.default_region": "Standard-Sprachregion",
        "settings.all_regions": "Alle Regionen",
        "settings.letter_language": "Sprache der Motivationsschreiben",
        "settings.letter_lang_auto": "Automatisch (nach Kanton / Region)",
        "settings.save_btn": "Einstellungen speichern",
        "settings.saved_ok": "Einstellungen wurden gespeichert.",
        "settings.sec_backup": "Lokales Backup (Export)",
        "settings.export_btn": "Profildaten als JSON exportieren",
        "settings.sec_audit": "Sicherheitsprotokoll (letzte 15 Ereignisse)",
        "settings.audit_empty": "Noch keine Ereignisse protokolliert.",
        "settings.sec_danger": "Gefahrenzone: Vollständige Datenlöschung",
        "settings.danger_warning": (
            "Dies löscht dein Profil, alle Noten, Zertifikate, Fähigkeiten, Firmen, "
            "Motivationsschreiben, Bewerbungen, hochgeladenen Dateien und generierten PDFs "
            "unwiderruflich vom lokalen System."
        ),
        "settings.confirm_prompt": "Zur Bestätigung genau `{word}` eingeben:",
        "settings.confirm_word": "LOESCHEN",
        "settings.wipe_btn": "Profil und alle Dateien unwiderruflich löschen",
        "settings.confirm_mismatch": "Bestätigungstext stimmt nicht überein. Es wurde nichts gelöscht.",
        "settings.wipe_ok": (
            "Alle Datenbankeinträge gelöscht ({uploads} hochgeladene Dateien, {pdfs} PDFs entfernt)."
        ),
    },
    "it": {
        "app.page_title": "AI Bewerbung Assistant — Svizzera",
        "app.sidebar_subtitle": "Apprendistati · Svizzera",
        "app.lang_label": "Sprache / Lingua / Язык",
        "app.profession_label": "Apprendistato target",
        "app.custom_profession_label": "Nome professione personalizzata",
        "app.custom_profession_placeholder": "es. Disegnatore/trice AFC architettura",
        "app.sidebar_footer": "Modalità locale · orientata nLPD",
        "nav.dashboard": "Dashboard",
        "nav.profile": "Il mio profilo",
        "nav.documents": "Documenti",
        "nav.search": "Ricerca aziende",
        "nav.letters": "Lettere di motivazione",
        "nav.applications": "Candidature",
        "nav.settings": "Impostazioni",
        "dashboard.title": "Dashboard",
        "dashboard.active_target": "Apprendistato selezionato: **{profession}**",
        "dashboard.companies": "Aziende trovate",
        "dashboard.letters": "Lettere preparate",
        "dashboard.awaiting": "In attesa di conferma",
        "dashboard.sent": "Candidature inviate",
        "dashboard.documents": "Documenti salvati",
        "dashboard.responses": "Risposte ricevute",
        "dashboard.interviews": "Colloqui",
        "dashboard.rejected": "Rifiuti",
        "dashboard.preview_notice": (
            "La dashboard completa con cronologia, filtri e accesso diretto "
            "a ogni lettera di motivazione arriva nella **Tappa 7**."
        ),
        "stage.search_title": "Ricerca aziende",
        "stage.search_label": "Tappa 4",
        "stage.search_details": (
            "Ricerca reale di posti di apprendistato per **{profession}** con filtri per cantone e regione linguistica."
        ),
        "stage.letters_title": "Lettere di motivazione",
        "stage.letters_label": "Tappe 3 e 5",
        "stage.letters_details": (
            "Generazione IA (solo dati verificati del profilo, mirata a **{profession}**) con esportazione PDF via ReportLab."
        ),
        "stage.applications_title": "Candidature",
        "stage.applications_label": "Tappa 6",
        "stage.applications_details": (
            "Invio tramite Gmail API, compilazione portali con Playwright (senza aggirare CAPTCHA) e conferma finale obbligatoria."
        ),
        # Profile
        "profile.title": "Il mio profilo",
        "profile.caption": (
            "Tutti i dati sono salvati localmente in SQLite e rappresentano l'unica "
            "base fattuale usata per creare le tue lettere di motivazione."
        ),
        "profile.active_profession": "Apprendistato attuale: **{profession}** (modificabile nella barra laterale)",
        "profile.tab_main": "Dati personali e lettera base",
        "profile.tab_grades": "Note scolastiche",
        "profile.tab_certs": "Certificati e diplomi",
        "profile.tab_skills": "Competenze e lingue",
        "profile.sec_contact": "Dati di contatto",
        "profile.full_name": "Nome e cognome",
        "profile.street": "Via e numero civico",
        "profile.postal_code": "NPA (4 cifre)",
        "profile.city": "Località",
        "profile.canton": "Cantone",
        "profile.choose_option": "Seleziona…",
        "profile.email": "Indirizzo e-mail",
        "profile.phone": "Numero di telefono",
        "profile.birth_date": "Data di nascita",
        "profile.nationality": "Nazionalità",
        "profile.languages": "Lingue (separate da virgola, es. Italiano madrelingua, Tedesco B1)",
        "profile.sec_links": "Link e profili online (opzionale)",
        "profile.github": "URL GitHub",
        "profile.linkedin": "URL LinkedIn",
        "profile.portfolio": "Portfolio / Sito web",
        "profile.sec_experience": "Esperienze, interessi e obiettivo",
        "profile.experience": "Esperienze pratiche, progetti e stage orientativi",
        "profile.experience_help": "Inserisci solo esperienze reali – l'IA non deve inventare fatti.",
        "profile.interests": "Interessi (professione e tempo libero)",
        "profile.career_goal": "Perché questo apprendistato? (obiettivo professionale)",
        "profile.sec_base_letter": "Lettera di motivazione di base",
        "profile.base_letter": "La tua lettera personale di partenza (modello di stile per l'IA)",
        "profile.base_letter_help": "Puoi modificare il testo qui oppure importarlo da un PDF/DOCX nella sezione 'Documenti'.",
        "profile.save_btn": "Salva profilo",
        "profile.saved_ok": "Profilo salvato localmente.",
        "profile.validation_error": "Errore di validazione ({field}): {msg}",
        "profile.sec_grades": "Inserisci le note scolastiche (scala svizzera 1.0 – 6.0)",
        "profile.grade_period": "Pagella / Semestre (es. 2025/2026, 2° semestre)",
        "profile.grade_subject": "Materia (es. Matematica)",
        "profile.grade_value": "Nota",
        "profile.grade_notes": "Osservazioni (opzionale)",
        "profile.grade_add_btn": "Aggiungi nota",
        "profile.grade_saved_ok": "Nota salvata.",
        "profile.grade_empty": "Nessuna nota ancora inserita.",
        "profile.grade_avg": "Media complessiva (note inserite)",
        "profile.delete_btn": "Elimina",
        "profile.check_input": "Controlla i dati inseriti: {msg}",
        "profile.sec_certs": "Certificati, diplomi e rapporti di stage",
        "profile.cert_no_file": "Nessun file collegato",
        "profile.cert_title": "Titolo (es. Multicheck, corso sicurezza)",
        "profile.cert_issuer": "Ente / Organizzazione",
        "profile.cert_date": "Data di rilascio (es. 2026-10-20)",
        "profile.cert_link_doc": "Collega un documento caricato (opzionale)",
        "profile.cert_desc": "Breve descrizione (solo fatti verificabili)",
        "profile.cert_add_btn": "Aggiungi certificato",
        "profile.cert_saved_ok": "Certificato aggiunto.",
        "profile.cert_empty": "Nessun certificato ancora inserito.",
        "profile.cert_no_date": "senza data",
        "profile.cert_issuer_label": "Ente",
        "profile.cert_desc_label": "Descrizione",
        "profile.cert_file_label": "File collegato",
        "profile.cert_delete_btn": "Elimina voce",
        "profile.sec_skills": "Competenze, strumenti e skill",
        "profile.skill_cat": "Categoria",
        "profile.skill_name": "Competenza / Strumento (es. Python, Linux, lavoro di squadra)",
        "profile.skill_level": "Livello",
        "profile.skill_notes": "Contesto / Prova (opzionale, es. progetto scolastico)",
        "profile.skill_add_btn": "Aggiungi competenza",
        "profile.skill_saved_ok": "Competenza salvata.",
        "profile.skill_empty": "Nessuna competenza ancora inserita.",
        # Documents
        "docs.title": "Documenti",
        "docs.caption": (
            "Tutti i file sono salvati esclusivamente in locale. "
            "Formati consentiti: {formats} (max. {max_mb} MB)."
        ),
        "docs.sec_upload": "Carica nuovo documento",
        "docs.file_label": "Seleziona file",
        "docs.type_label": "Tipo di documento",
        "docs.default_attach": "Allega automaticamente a ogni candidatura",
        "docs.upload_btn": "Carica ed estrai testo",
        "docs.warn_select_file": "Seleziona prima un file.",
        "docs.warn_duplicate": "Questo file esiste già come '{name}' (checksum SHA-256 identico).",
        "docs.saved_ok": "Documento '{name}' salvato localmente.",
        "docs.save_error": "Errore nel salvataggio del documento: {err}",
        "docs.sec_list": "Documenti salvati",
        "docs.empty": "Nessun documento ancora caricato.",
        "docs.uploaded_at": "Caricato il",
        "docs.active_ai": "Attivo nel contesto IA",
        "docs.default_attach_short": "Allegato standard",
        "docs.save_flags_btn": "Salva opzioni",
        "docs.flags_saved_ok": "Salvato.",
        "docs.download_btn": "Scarica",
        "docs.missing_file": "File locale mancante sul disco.",
        "docs.invalid_path": "Percorso file non valido.",
        "docs.use_as_base_btn": "Usa come lettera di motivazione base",
        "docs.used_as_base_ok": "Testo copiato in 'Il mio profilo'.",
        "docs.delete_btn": "Elimina documento",
        "docs.deleted_ok": "Documento e file eliminati.",
        "docs.preview_label": "Testo estratto (anteprima)",
        # Settings
        "settings.title": "Impostazioni",
        "settings.active_setup": "Selezione attiva",
        "settings.current_ui_lang": "Lingua interfaccia",
        "settings.current_profession": "Apprendistato target",
        "settings.active_setup_hint": "Puoi cambiare lingua e professione in qualsiasi momento nella barra laterale.",
        "settings.sec_api": "Stato API e integrazioni (da variabili d'ambiente)",
        "settings.api_caption": "Le chiavi API non vengono mai salvate in chiaro nel database.",
        "settings.openai_key": "Chiave API IA",
        "settings.openai_model": "Modello IA",
        "settings.search_provider": "Provider di ricerca",
        "settings.search_key": "Chiave API ricerca",
        "settings.gmail_creds": "Credenziali OAuth Gmail",
        "settings.configured": "Configurata",
        "settings.not_set": "Non impostata",
        "settings.found": "Trovate",
        "settings.not_found": "Non ancora presenti",
        "settings.sec_privacy": "Privacy (nLPD) e filtri predefiniti",
        "settings.default_canton": "Cantone predefinito",
        "settings.all_cantons": "Tutti i cantoni",
        "settings.default_region": "Regione linguistica predefinita",
        "settings.all_regions": "Tutte le regioni",
        "settings.letter_language": "Lingua delle lettere di motivazione",
        "settings.letter_lang_auto": "Automatica (in base a cantone / regione)",
        "settings.save_btn": "Salva impostazioni",
        "settings.saved_ok": "Impostazioni salvate.",
        "settings.sec_backup": "Backup locale (esportazione)",
        "settings.export_btn": "Esporta dati del profilo in JSON",
        "settings.sec_audit": "Registro di sicurezza (ultimi 15 eventi)",
        "settings.audit_empty": "Nessun evento ancora registrato.",
        "settings.sec_danger": "Zona di pericolo: cancellazione completa dei dati",
        "settings.danger_warning": (
            "Questa azione elimina in modo irreversibile il profilo, le note, i certificati, "
            "le competenze, le aziende, le lettere, le candidature, i file caricati e i PDF generati."
        ),
        "settings.confirm_prompt": "Per confermare scrivi esattamente `{word}`:",
        "settings.confirm_word": "ELIMINA",
        "settings.wipe_btn": "Elimina profilo e tutti i file definitivamente",
        "settings.confirm_mismatch": "Testo di conferma non corrispondente. Nulla è stato eliminato.",
        "settings.wipe_ok": (
            "Tutti i dati del database eliminati ({uploads} file caricati e {pdfs} PDF rimossi)."
        ),
    },
    "ru": {
        "app.page_title": "AI Bewerbung Assistant — Швейцария",
        "app.sidebar_subtitle": "Lehrstellen / Apprendistato · CH",
        "app.lang_label": "Sprache / Lingua / Язык",
        "app.profession_label": "Целевая профессия",
        "app.custom_profession_label": "Название своей профессии",
        "app.custom_profession_placeholder": "например, Zeichner/in EFZ Architektur",
        "app.sidebar_footer": "Локальный режим · revDSG / nLPD",
        "nav.dashboard": "Dashboard",
        "nav.profile": "Мой профиль",
        "nav.documents": "Документы",
        "nav.search": "Поиск компаний",
        "nav.letters": "Мотивационные письма",
        "nav.applications": "Заявки",
        "nav.settings": "Настройки",
        "dashboard.title": "Dashboard",
        "dashboard.active_target": "Выбранная профессия: **{profession}**",
        "dashboard.companies": "Найдено компаний",
        "dashboard.letters": "Подготовлено писем",
        "dashboard.awaiting": "Ждут подтверждения",
        "dashboard.sent": "Отправлено заявок",
        "dashboard.documents": "Документов в хранилище",
        "dashboard.responses": "Получено ответов",
        "dashboard.interviews": "Собеседования",
        "dashboard.rejected": "Отказы",
        "dashboard.preview_notice": (
            "Полная панель аналитики с историей, фильтрами и быстрым доступом "
            "к каждому мотивационному письму появится на **Этапе 7**."
        ),
        "stage.search_title": "Поиск компаний",
        "stage.search_label": "Этап 4",
        "stage.search_details": (
            "Живой поиск вакансий (Lehrstelle / Apprendistato) по профессии **{profession}** с фильтрами по кантону и языковому региону."
        ),
        "stage.letters_title": "Мотивационные письма",
        "stage.letters_label": "Этапы 3 и 5",
        "stage.letters_details": (
            "ИИ-генерация (только по реальным данным профиля, под **{profession}**) + экспорт PDF через ReportLab."
        ),
        "stage.applications_title": "Заявки",
        "stage.applications_label": "Этап 6",
        "stage.applications_details": (
            "Отправка через Gmail API, автозаполнение порталов через Playwright (без обхода CAPTCHA) и обязательное подтверждение перед отправкой."
        ),
        # Profile
        "profile.title": "Мой профиль",
        "profile.caption": (
            "Все данные сохраняются локально в SQLite и служат единственным "
            "источником фактов для генерации мотивационных писем."
        ),
        "profile.active_profession": "Текущая профессия: **{profession}** (меняется в боковой панели слева)",
        "profile.tab_main": "Личные данные и базовое письмо",
        "profile.tab_grades": "Школьные оценки",
        "profile.tab_certs": "Сертификаты и дипломы",
        "profile.tab_skills": "Навыки и языки",
        "profile.sec_contact": "Контактные данные",
        "profile.full_name": "Имя и фамилия",
        "profile.street": "Улица и номер дома",
        "profile.postal_code": "Индекс PLZ (4 цифры)",
        "profile.city": "Город",
        "profile.canton": "Кантон",
        "profile.choose_option": "Выберите…",
        "profile.email": "Электронная почта",
        "profile.phone": "Телефон",
        "profile.birth_date": "Дата рождения",
        "profile.nationality": "Гражданство",
        "profile.languages": "Языки (через запятую, например: Немецкий B1, Итальянский B2)",
        "profile.sec_links": "Ссылки и онлайн-профили (необязательно)",
        "profile.github": "GitHub URL",
        "profile.linkedin": "LinkedIn URL",
        "profile.portfolio": "Портфолио / Сайт",
        "profile.sec_experience": "Опыт, интересы и цель",
        "profile.experience": "Практический опыт, проекты и стажировки (Schnupperlehre / stage)",
        "profile.experience_help": "Указывай только реальный опыт — ИИ запрещено выдумывать факты.",
        "profile.interests": "Интересы (по профессии и в свободное время)",
        "profile.career_goal": "Почему именно эта профессия? (карьерная цель)",
        "profile.sec_base_letter": "Базовое мотивационное письмо",
        "profile.base_letter": "Твой исходный текст (ориентир стиля для ИИ)",
        "profile.base_letter_help": "Можно редактировать здесь или подтянуть текст из PDF/DOCX в разделе «Документы».",
        "profile.save_btn": "Сохранить профиль",
        "profile.saved_ok": "Профиль сохранён локально.",
        "profile.validation_error": "Ошибка проверки ({field}): {msg}",
        "profile.sec_grades": "Школьные оценки (швейцарская шкала 1.0 – 6.0)",
        "profile.grade_period": "Табель / Семестр (напр., 2025/2026, 2-й семестр)",
        "profile.grade_subject": "Предмет (напр., Математика)",
        "profile.grade_value": "Оценка",
        "profile.grade_notes": "Примечание (необязательно)",
        "profile.grade_add_btn": "Добавить оценку",
        "profile.grade_saved_ok": "Оценка сохранена.",
        "profile.grade_empty": "Оценки пока не добавлены.",
        "profile.grade_avg": "Средний балл (по добавленным оценкам)",
        "profile.delete_btn": "Удалить",
        "profile.check_input": "Проверьте ввод: {msg}",
        "profile.sec_certs": "Сертификаты, дипломы и отчёты о стажировках",
        "profile.cert_no_file": "Файл не прикреплён",
        "profile.cert_title": "Название (напр., Multicheck, курс безопасности)",
        "profile.cert_issuer": "Организация / Кто выдал",
        "profile.cert_date": "Дата выдачи (напр., 2026-10-20)",
        "profile.cert_link_doc": "Привязать загруженный документ (необязательно)",
        "profile.cert_desc": "Краткое описание (только подтверждённые факты)",
        "profile.cert_add_btn": "Добавить сертификат",
        "profile.cert_saved_ok": "Сертификат добавлен.",
        "profile.cert_empty": "Сертификаты пока не добавлены.",
        "profile.cert_no_date": "без даты",
        "profile.cert_issuer_label": "Выдан",
        "profile.cert_desc_label": "Описание",
        "profile.cert_file_label": "Прикреплённый файл",
        "profile.cert_delete_btn": "Удалить запись",
        "profile.sec_skills": "Навыки, инструменты и компетенции",
        "profile.skill_cat": "Категория",
        "profile.skill_name": "Навык / Инструмент (напр., Python, Linux, командная работа)",
        "profile.skill_level": "Уровень",
        "profile.skill_notes": "Контекст / Подтверждение (необязательно)",
        "profile.skill_add_btn": "Добавить навык",
        "profile.skill_saved_ok": "Навык сохранён.",
        "profile.skill_empty": "Навыки пока не добавлены.",
        # Documents
        "docs.title": "Документы",
        "docs.caption": (
            "Все файлы хранятся только локально. "
            "Разрешённые форматы: {formats} (макс. {max_mb} МБ)."
        ),
        "docs.sec_upload": "Загрузить новый документ",
        "docs.file_label": "Выбрать файл",
        "docs.type_label": "Тип документа",
        "docs.default_attach": "Прикреплять по умолчанию к каждой заявке",
        "docs.upload_btn": "Загрузить и извлечь текст",
        "docs.warn_select_file": "Сначала выберите файл.",
        "docs.warn_duplicate": "Этот файл уже загружен как '{name}' (совпадает SHA-256).",
        "docs.saved_ok": "Документ '{name}' сохранён локально.",
        "docs.save_error": "Ошибка сохранения документа: {err}",
        "docs.sec_list": "Сохранённые документы",
        "docs.empty": "Документы пока не загружены.",
        "docs.uploaded_at": "Загружен",
        "docs.active_ai": "Использовать для ИИ",
        "docs.default_attach_short": "Вложение по умолчанию",
        "docs.save_flags_btn": "Сохранить опции",
        "docs.flags_saved_ok": "Сохранено.",
        "docs.download_btn": "Скачать",
        "docs.missing_file": "Локальный файл не найден на диске.",
        "docs.invalid_path": "Некорректный путь к файлу.",
        "docs.use_as_base_btn": "Взять как базовое мотивационное письмо",
        "docs.used_as_base_ok": "Текст скопирован в «Мой профиль».",
        "docs.delete_btn": "Удалить документ",
        "docs.deleted_ok": "Документ и файл удалены.",
        "docs.preview_label": "Извлечённый текст (предпросмотр)",
        # Settings
        "settings.title": "Настройки",
        "settings.active_setup": "Текущий выбор",
        "settings.current_ui_lang": "Язык интерфейса",
        "settings.current_profession": "Целевая профессия",
        "settings.active_setup_hint": "Язык интерфейса и профессию можно в любой момент переключить в левой панели.",
        "settings.sec_api": "Статус API и интеграций (из переменных окружения)",
        "settings.api_caption": "API-ключи никогда не хранятся в открытом виде в базе данных.",
        "settings.openai_key": "API-ключ нейросети",
        "settings.openai_model": "Модель ИИ",
        "settings.search_provider": "Поисковый провайдер",
        "settings.search_key": "API-ключ поиска",
        "settings.gmail_creds": "Gmail OAuth Credentials",
        "settings.configured": "Настроен",
        "settings.not_set": "Не задан",
        "settings.found": "Найдены",
        "settings.not_found": "Пока не добавлены",
        "settings.sec_privacy": "Приватность (revDSG / nLPD) и фильтры по умолчанию",
        "settings.default_canton": "Кантон по умолчанию",
        "settings.all_cantons": "Все кантоны",
        "settings.default_region": "Языковой регион по умолчанию",
        "settings.all_regions": "Все регионы",
        "settings.letter_language": "Язык мотивационных писем",
        "settings.letter_lang_auto": "Авто (по кантону / региону компании)",
        "settings.save_btn": "Сохранить настройки",
        "settings.saved_ok": "Настройки сохранены.",
        "settings.sec_backup": "Локальная резервная копия (экспорт)",
        "settings.export_btn": "Экспортировать профиль в JSON",
        "settings.sec_audit": "Журнал безопасности (последние 15 событий)",
        "settings.audit_empty": "Событий пока нет.",
        "settings.sec_danger": "Опасная зона: полное удаление данных",
        "settings.danger_warning": (
            "Это безвозвратно удалит профиль, все оценки, сертификаты, навыки, компании, "
            "письма, заявки, загруженные файлы и сгенерированные PDF с компьютера."
        ),
        "settings.confirm_prompt": "Для подтверждения введите точно `{word}`:",
        "settings.confirm_word": "УДАЛИТЬ",
        "settings.wipe_btn": "Безвозвратно удалить профиль и все файлы",
        "settings.confirm_mismatch": "Текст подтверждения не совпадает. Ничего не удалено.",
        "settings.wipe_ok": (
            "База данных очищена (удалено загруженных файлов: {uploads}, PDF: {pdfs})."
        ),
    },
}

_DOC_TYPE_I18N: dict[str, dict[str, str]] = {
    "de": {
        "base_motivation": "Basis-Motivationsschreiben",
        "cv": "Lebenslauf (CV)",
        "grade_report": "Schulzeugnis",
        "certificate": "Zertifikat / Diplom",
        "taster_report": "Schnupperlehrbericht / Stage",
        "other": "Sonstiges Dokument",
    },
    "it": {
        "base_motivation": "Lettera di motivazione base",
        "cv": "Curriculum vitae (CV)",
        "grade_report": "Pagella scolastica",
        "certificate": "Certificato / Diploma",
        "taster_report": "Rapporto di stage orientativo",
        "other": "Altro documento",
    },
    "ru": {
        "base_motivation": "Базовое мотивационное письмо",
        "cv": "Резюме (CV)",
        "grade_report": "Школьный табель / оценки",
        "certificate": "Сертификат / Диплом",
        "taster_report": "Отчёт о стажировке (Schnupperlehre / stage)",
        "other": "Другой документ",
    },
}

_SKILL_CATEGORY_I18N: dict[str, dict[str, str]] = {
    "de": {
        "technical": "Technisch / IT",
        "tool": "Tools / Software",
        "language": "Sprache",
        "soft_skill": "Sozialkompetenz",
        "other": "Sonstiges",
    },
    "it": {
        "technical": "Tecnico / Informatica",
        "tool": "Strumenti / Software",
        "language": "Lingua",
        "soft_skill": "Competenze trasversali",
        "other": "Altro",
    },
    "ru": {
        "technical": "Технические / IT",
        "tool": "Инструменты / ПО",
        "language": "Языки",
        "soft_skill": "Soft skills",
        "other": "Другое",
    },
}

# Stabile Werte fuer DB -> uebersetzte Anzeige
_PROFICIENCY_I18N: dict[str, dict[str, str]] = {
    "de": {
        "Grundkenntnisse": "Grundkenntnisse",
        "Gut": "Gut",
        "Sehr gut": "Sehr gut",
        "Fliessend / Sicher": "Fliessend / Sicher",
        "Muttersprache": "Muttersprache",
        "A1": "A1", "A2": "A2", "B1": "B1", "B2": "B2", "C1": "C1", "C2": "C2",
    },
    "it": {
        "Grundkenntnisse": "Conoscenze di base",
        "Gut": "Buono",
        "Sehr gut": "Molto buono",
        "Fliessend / Sicher": "Fluente / Sicuro",
        "Muttersprache": "Madrelingua",
        "A1": "A1", "A2": "A2", "B1": "B1", "B2": "B2", "C1": "C1", "C2": "C2",
    },
    "ru": {
        "Grundkenntnisse": "Базовые знания",
        "Gut": "Хорошо",
        "Sehr gut": "Очень хорошо",
        "Fliessend / Sicher": "Свободно / Уверенно",
        "Muttersprache": "Родной",
        "A1": "A1", "A2": "A2", "B1": "B1", "B2": "B2", "C1": "C1", "C2": "C2",
    },
}

_STATUS_I18N: dict[str, dict[str, str]] = {
    "de": {
        "draft": "Entwurf",
        "awaiting_confirmation": "Wartet auf Bestätigung",
        "sent": "Gesendet",
        "response_received": "Antwort erhalten",
        "interview": "Vorstellungsgespräch",
        "rejected": "Absage",
        "withdrawn": "Zurückgezogen",
    },
    "it": {
        "draft": "Bozza",
        "awaiting_confirmation": "In attesa di conferma",
        "sent": "Inviata",
        "response_received": "Risposta ricevuta",
        "interview": "Colloquio",
        "rejected": "Rifiuto",
        "withdrawn": "Ritirata",
    },
    "ru": {
        "draft": "Черновик",
        "awaiting_confirmation": "Ждёт подтверждения",
        "sent": "Отправлено",
        "response_received": "Ответ получен",
        "interview": "Собеседование",
        "rejected": "Отказ",
        "withdrawn": "Отозвана",
    },
}

_STATUS_I18N["ru"]["response_received"] = "Ответ получен"

PRIVACY_CONSENT_I18N: dict[str, str] = {
    "de": (
        "Ich stimme zu, dass ausgewählte Angaben aus meinem lokalen Profil "
        "(Basis-Motivationsschreiben, Fähigkeiten, Noten, Zertifikate) ausschliesslich "
        "zur Generierung individueller Motivationsschreiben an die konfigurierte KI-API "
        "übermittelt werden dürfen. Bei lokalem Ollama-Betrieb bleiben alle Daten auf dem Gerät. "
        "Dokumente werden niemals ohne meine ausdrückliche Bestätigung an Unternehmen gesendet."
    ),
    "it": (
        "Acconsento che i dati selezionati del mio profilo locale "
        "(lettera di motivazione base, competenze, note, certificati) siano inviati "
        "esclusivamente all'API IA configurata per generare lettere personalizzate. "
        "Con Ollama in locale tutti i dati restano sul dispositivo. "
        "Nessun documento viene inviato alle aziende senza la mia conferma esplicita."
    ),
    "ru": (
        "Я согласен, что выбранные данные из локального профиля "
        "(базовое письмо, навыки, оценки, сертификаты) передаются исключительно "
        "в настроенный ИИ-API для генерации мотивационных писем. "
        "При локальном запуске Ollama все данные остаются на компьютере. "
        "Документы никогда не отправляются компаниям без моего явного подтверждения."
    ),
}
_EXTRA_TRANSLATIONS: dict[str, dict[str, str]] = {
    "de": {
        "app.profession_placeholder": "Beruf eintippen (z. B. Inform, Cyber, Elektro…)",
        "app.profession_not_selected": "Noch keine Lehrstelle ausgewählt",
        "dashboard.no_target_hint": "Wähle links eine Lehrstelle aus (einfach lostippen oder eigenen Beruf eingeben).",
        "profile.search_canton_placeholder": "Kanton eintippen (z. B. TI, ZH, Bern…)",
        "profile.skill_placeholder": "Fähigkeit eintippen oder auswählen (z. B. Python, SQL…)",
        "profile.skill_level_placeholder": "Niveau wählen…",
        "settings.sec_catalog": "Berufskatalog (orientamento.ch / berufsberatung.ch / SDBB)",
        "settings.catalog_count": "Aktuell im lokalen Suchkatalog: **{count}** Berufe",
        "settings.catalog_hint": (
            "Du kannst jederzeit eine eigene CSV- oder JSON-Datei importieren "
            "(Spalten: `code`, `level`, `title_de`/`de`/`name`, `title_it`, `title_ru`, `keywords`, `official_url`)."
        ),
        "settings.catalog_upload_label": "Katalog-Datei (.csv / .json) hochladen",
        "settings.catalog_import_btn": "Berufe importieren",
        "settings.catalog_import_ok": "{count} Berufseinträge wurden in SQLite importiert / aktualisiert.",
        "settings.catalog_import_err": "Import fehlgeschlagen: {err}",
    },
    "it": {
        "app.profession_placeholder": "Scrivi la professione (es. Inform, Cyber, Elettr…)",
        "app.profession_not_selected": "Nessun apprendistato selezionato",
        "dashboard.no_target_hint": "Seleziona un apprendistato a sinistra (inizia a scrivere o inseriscine uno nuovo).",
        "profile.search_canton_placeholder": "Scrivi il cantone (es. TI, ZH, Berna…)",
        "profile.skill_placeholder": "Scrivi o scegli una competenza (es. Python, SQL…)",
        "profile.skill_level_placeholder": "Seleziona livello…",
        "settings.sec_catalog": "Catalogo professioni (orientamento.ch / berufsberatung.ch / CSFO)",
        "settings.catalog_count": "Professioni nel catalogo locale: **{count}**",
        "settings.catalog_hint": (
            "Puoi importare un file CSV o JSON personalizzato "
            "(colonne: `code`, `level`, `title_de`/`de`/`name`, `title_it`, `title_ru`, `keywords`, `official_url`)."
        ),
        "settings.catalog_upload_label": "Carica file catalogo (.csv / .json)",
        "settings.catalog_import_btn": "Importa professioni",
        "settings.catalog_import_ok": "{count} professioni importate / aggiornate in SQLite.",
        "settings.catalog_import_err": "Importazione non riuscita: {err}",
    },
    "ru": {
        "app.profession_placeholder": "Начни вводить (напр. информат, кибер, электр…)",
        "app.profession_not_selected": "Профессия пока не выбрана",
        "dashboard.no_target_hint": "Выбери профессию в поле слева — просто начни печатать первые буквы или впиши свою.",
        "profile.search_canton_placeholder": "Начни вводить кантон (TI, Тичино, ZH…)",
        "profile.skill_placeholder": "Начни вводить или выбери навык (Python, SQL…)",
        "profile.skill_level_placeholder": "Выбери уровень…",
        "settings.sec_catalog": "Каталог профессий (orientamento.ch / berufsberatung.ch / SDBB)",
        "settings.catalog_count": "Сейчас в локальном поиске: **{count}** профессий",
        "settings.catalog_hint": (
            "Можно загрузить свой CSV или JSON со всеми профессиями "
            "(колонки: `code`, `level`, `title_de`/`de`/`name`, `title_it`, `title_ru`, `keywords`, `official_url`)."
        ),
        "settings.catalog_upload_label": "Загрузить файл каталога (.csv / .json)",
        "settings.catalog_import_btn": "Импортировать профессии",
        "settings.catalog_import_ok": "Импортировано / обновлено записей в SQLite: {count}.",
        "settings.catalog_import_err": "Ошибка импорта: {err}",
    },
}
for _lang, _entries in _EXTRA_TRANSLATIONS.items():
    TRANSLATIONS[_lang].update(_entries)

# Standard-Exporte fuer Rueckwaertskompatibilitaet
PROFICIENCY_LEVELS: tuple[str, ...] = tuple(_PROFICIENCY_I18N["de"].keys())
DOC_TYPE_LABELS: dict[str, str] = _DOC_TYPE_I18N["de"]
SKILL_CATEGORIES: dict[str, str] = _SKILL_CATEGORY_I18N["de"]
STATUS_LABELS: dict[str, str] = _STATUS_I18N["de"]
PRIVACY_CONSENT_TEXT: str = PRIVACY_CONSENT_I18N["de"]


def normalize_lang(lang: str | None) -> str:
    if lang in UI_LANGUAGES:
        return str(lang)
    return DEFAULT_UI_LANGUAGE


def t(key: str, lang: str = DEFAULT_UI_LANGUAGE, **kwargs) -> str:
    safe_lang = normalize_lang(lang)
    template = TRANSLATIONS.get(safe_lang, {}).get(key) or TRANSLATIONS["de"].get(key) or key
    return template.format(**kwargs) if kwargs else template


def get_doc_type_labels(lang: str = DEFAULT_UI_LANGUAGE) -> dict[str, str]:
    return _DOC_TYPE_I18N.get(normalize_lang(lang), _DOC_TYPE_I18N["de"])


def get_skill_categories(lang: str = DEFAULT_UI_LANGUAGE) -> dict[str, str]:
    return _SKILL_CATEGORY_I18N.get(normalize_lang(lang), _SKILL_CATEGORY_I18N["de"])


def get_proficiency_label(value: str, lang: str = DEFAULT_UI_LANGUAGE) -> str:
    return _PROFICIENCY_I18N.get(normalize_lang(lang), _PROFICIENCY_I18N["de"]).get(value, value)


def get_status_labels(lang: str = DEFAULT_UI_LANGUAGE) -> dict[str, str]:
    return _STATUS_I18N.get(normalize_lang(lang), _STATUS_I18N["de"])


def get_privacy_consent_text(lang: str = DEFAULT_UI_LANGUAGE) -> str:
    return PRIVACY_CONSENT_I18N.get(normalize_lang(lang), PRIVACY_CONSENT_I18N["de"])