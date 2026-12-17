from __future__ import annotations

import streamlit as st

from database.db import get_connection
from database.repositories import SettingsRepository
from services.ai_service import LANGS, generate_letter

TEXT = {
    "de": ["Motivationsschreiben", "Firma", "Website", "Stelle", "Inseratetext (optional)", "Sprache", "Erstellen",
           "Bitte zuerst in den Einstellungen der Datenübermittlung an OpenAI zustimmen.", "Bitte prüfen, nicht belegt:", "Speichern", "Herunterladen", "Gespeichert"],
    "it": ["Lettere di motivazione", "Azienda", "Sito web", "Posto", "Testo dell'annuncio (facoltativo)", "Lingua", "Genera",
           "Prima acconsenti nelle impostazioni all'invio dei dati a OpenAI.", "Da controllare, non documentato:", "Salva", "Scarica", "Salvato"],
    "ru": ["Мотивационные письма", "Фирма", "Сайт", "Место", "Текст объявления (необязательно)", "Язык", "Создать",
           "Сначала дай в настройках согласие на передачу данных в OpenAI.", "Проверь, не подтверждено профилем:", "Сохранить", "Скачать", "Сохранено"],
}


def _save(company, website, role, ad, letter, notes, research, model):
    key = f"{company}|{role}".casefold()
    with get_connection() as conn:
        company_id = conn.execute(
            "INSERT INTO companies (name, website, role_title, job_description, dedup_key) VALUES (?,?,?,?,?) "
            "ON CONFLICT(dedup_key) DO UPDATE SET website=excluded.website, job_description=excluded.job_description "
            "RETURNING id", (company, website, role, ad, key)).fetchone()[0]
        conn.execute(
            "INSERT INTO motivation_letters (company_id, subject_line, letter_body, company_focus_notes, "
            "verification_notes, model_used) VALUES (?,?,?,?,?,?)",
            (company_id, letter.subject, letter.body, research, "\n".join(notes), model))


def render_letters_page(lang: str, role_default: str) -> None:
    x = TEXT[lang]
    st.title(x[0])
    settings = SettingsRepository()
    consent = settings.get_bool("openai_data_consent")
    if not consent:
        st.warning(x[7])
    company = st.text_input(x[1]).strip()
    website = st.text_input(x[2]).strip()
    role = st.text_input(x[3], value=role_default).strip()
    ad = st.text_area(x[4])
    codes = list(LANGS)
    saved = settings.get("letter_language", "auto")
    letter_lang = st.selectbox(x[5], codes, index=codes.index(saved if saved in codes else "it"))
    if st.button(x[6], type="primary", disabled=not (consent and company and role)):
        try:
            with st.spinner("…"):
                letter, notes, research, model = generate_letter(company, website, role, ad, letter_lang)
            _save(company, website, role, ad, letter, notes, research, model)
        except Exception as exc:
            st.error(str(exc))

    with get_connection() as conn:
        rows = conn.execute(
            "SELECT l.*, c.name FROM motivation_letters l JOIN companies c ON c.id=l.company_id "
            "ORDER BY l.id DESC").fetchall()
    for r in rows:
        with st.expander(f"{r['name']} — {r['subject_line']} (#{r['id']})"):
            if r["verification_notes"]:
                st.warning(f"{x[8]}\n\n{r['verification_notes']}")
            body = st.text_area(r["subject_line"], r["letter_body"], height=400, key=f"body{r['id']}")
            if st.button(x[9], key=f"save{r['id']}"):
                with get_connection() as conn:
                    conn.execute("UPDATE motivation_letters SET letter_body=?, updated_at=datetime('now') WHERE id=?",
                                 (body, r["id"]))
                st.success(x[11])
            st.download_button(x[10], body, f"letter_{r['id']}.txt", key=f"dl{r['id']}")
            st.markdown(r["company_focus_notes"])
