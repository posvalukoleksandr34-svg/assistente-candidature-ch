from __future__ import annotations

import json
from pathlib import Path

import streamlit as st

from config.settings import (
    DATA_DIR,
    DEFAULT_UI_LANGUAGE,
    GENERATED_PDF_DIR,
    LETTER_LANGUAGES,
    SWISS_CANTONS,
    UI_LANGUAGES,
    UPLOADS_DIR,
    get_canton_label,
    get_region_label,
    get_settings,
)
from core.security import clear_directory_contents, mask_secret
from database.db import wipe_database_tables
from database.repositories import (
    AuditRepository,
    CertificateRepository,
    GradeRepository,
    ProfessionCatalogRepository,
    ProfileRepository,
    SettingsRepository,
    SkillRepository,
)
from services.profession_catalog import import_catalog_from_bytes
from ui.i18n import get_privacy_consent_text, t


def render_settings_page(
    lang: str = DEFAULT_UI_LANGUAGE,
    active_profession: str = "",
) -> None:
    st.title(t("settings.title", lang))
    runtime = get_settings()
    settings_repo = SettingsRepository()
    audit_repo = AuditRepository()
    catalog_repo = ProfessionCatalogRepository()

    st.subheader(t("settings.active_setup", lang))
    a1, a2 = st.columns(2)
    a1.write(f"**{t('settings.current_ui_lang', lang)}:** {UI_LANGUAGES.get(lang, lang)}")
    a2.write(f"**{t('settings.current_profession', lang)}:** {active_profession or t('app.profession_not_selected', lang)}")
    st.caption(t("settings.active_setup_hint", lang))

    st.divider()
    st.subheader(t("settings.sec_catalog", lang))
    st.write(t("settings.catalog_count", lang, count=catalog_repo.count()))
    st.caption(t("settings.catalog_hint", lang))
    with st.form("catalog_import_form", clear_on_submit=True):
        catalog_file = st.file_uploader(
            t("settings.catalog_upload_label", lang),
            type=["csv", "json"],
        )
        if st.form_submit_button(t("settings.catalog_import_btn", lang)):
            if catalog_file is None:
                st.warning(t("docs.warn_select_file", lang))
            else:
                try:
                    imported = import_catalog_from_bytes(catalog_file.getvalue(), catalog_file.name)
                    audit_repo.log("import", "professions_catalog", str(imported), catalog_file.name)
                    st.success(t("settings.catalog_import_ok", lang, count=imported))
                    st.rerun()
                except Exception as exc:
                    st.error(t("settings.catalog_import_err", lang, err=exc))

    st.divider()
    st.subheader(t("settings.sec_api", lang))
    st.caption(t("settings.api_caption", lang))

    c1, c2 = st.columns(2)
    with c1:
        openai_status = (
            f"{t('settings.configured', lang)} (`{mask_secret(runtime.openai_api_key)}`)"
            if runtime.openai_api_key
            else t("settings.not_set", lang)
        )
        st.write(f"**{t('settings.openai_key', lang)}:** {openai_status}")
        st.write(f"**{t('settings.openai_model', lang)}:** `{runtime.openai_model}`")
        st.write(f"**{t('settings.search_provider', lang)}:** `{runtime.search_api_provider}`")
    with c2:
        search_status = (
            f"{t('settings.configured', lang)} (`{mask_secret(runtime.search_api_key)}`)"
            if runtime.search_api_key
            else t("settings.not_set", lang)
        )
        st.write(f"**{t('settings.search_key', lang)}:** {search_status}")
        gmail_exists = Path(runtime.gmail_credentials_path).exists()
        gmail_status = t("settings.found", lang) if gmail_exists else t("settings.not_found", lang)
        st.write(
            f"**{t('settings.gmail_creds', lang)}:** {gmail_status} (`{runtime.gmail_credentials_path}`)"
        )

    st.divider()
    st.subheader(t("settings.sec_privacy", lang))
    current_consent = settings_repo.get_bool("openai_data_consent", default=False)
    current_canton = settings_repo.get("default_canton", "")
    current_region = settings_repo.get("default_region", "")
    current_letter_lang = settings_repo.get("letter_language", "auto")

    canton_codes = list(SWISS_CANTONS.keys())
    canton_labels = [get_canton_label(code, lang) for code in canton_codes]
    label_to_canton = dict(zip(canton_labels, canton_codes))
    canton_index = canton_codes.index(current_canton) if current_canton in canton_codes else None

    region_codes = ["DE", "FR", "IT", "RM"]
    region_labels = [get_region_label(code, lang) for code in region_codes]
    label_to_region = dict(zip(region_labels, region_codes))
    region_index = region_codes.index(current_region) if current_region in region_codes else None

    letter_lang_options = list(LETTER_LANGUAGES.keys())

    with st.form("app_settings_form"):
        consent = st.checkbox(get_privacy_consent_text(lang), value=current_consent)
        f1, f2, f3 = st.columns(3)
        with f1:
            selected_canton_label = st.selectbox(
                t("settings.default_canton", lang),
                options=canton_labels,
                index=canton_index,
                placeholder=t("profile.search_canton_placeholder", lang),
            )
            canton_val = label_to_canton.get(selected_canton_label, "") if selected_canton_label else ""
        with f2:
            selected_region_label = st.selectbox(
                t("settings.default_region", lang),
                options=region_labels,
                index=region_index,
                placeholder=t("settings.all_regions", lang),
            )
            region_val = label_to_region.get(selected_region_label, "") if selected_region_label else ""
        with f3:
            letter_lang_val = st.selectbox(
                t("settings.letter_language", lang),
                options=letter_lang_options,
                index=letter_lang_options.index(current_letter_lang)
                if current_letter_lang in letter_lang_options
                else 0,
                format_func=lambda code: t("settings.letter_lang_auto", lang)
                if code == "auto"
                else LETTER_LANGUAGES[code],
            )

        if st.form_submit_button(t("settings.save_btn", lang), type="primary"):
            settings_repo.set("openai_data_consent", "1" if consent else "0")
            settings_repo.set("default_canton", canton_val)
            settings_repo.set("default_region", region_val)
            settings_repo.set("letter_language", letter_lang_val)
            audit_repo.log("update", "app_settings", "global", "Settings updated")
            st.success(t("settings.saved_ok", lang))

    st.divider()
    st.subheader(t("settings.sec_backup", lang))
    export_payload = {
        "profile": ProfileRepository().get(),
        "grades": GradeRepository().list_all(),
        "certificates": CertificateRepository().list_all(),
        "skills": SkillRepository().list_all(),
        "target_profession_code": settings_repo.get("target_profession_code", ""),
        "target_profession_label": settings_repo.get("target_profession_label", ""),
        "ui_language": lang,
    }
    st.download_button(
        label=t("settings.export_btn", lang),
        data=json.dumps(export_payload, ensure_ascii=False, indent=2),
        file_name="bewerbung_profil_export.json",
        mime="application/json",
    )

    st.divider()
    st.subheader(t("settings.sec_audit", lang))
    logs = audit_repo.list_recent(limit=15)
    if not logs:
        st.info(t("settings.audit_empty", lang))
    else:
        st.dataframe(logs, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader(t("settings.sec_danger", lang))
    st.warning(t("settings.danger_warning", lang))
    confirm_word = t("settings.confirm_word", lang)
    confirm_text = st.text_input(t("settings.confirm_prompt", lang, word=confirm_word), value="")
    if st.button(t("settings.wipe_btn", lang), type="secondary"):
        if confirm_text.strip() != confirm_word:
            st.error(t("settings.confirm_mismatch", lang))
        else:
            deleted_uploads = clear_directory_contents(UPLOADS_DIR, DATA_DIR)
            deleted_pdfs = clear_directory_contents(GENERATED_PDF_DIR, DATA_DIR)
            wipe_database_tables()
            st.success(t("settings.wipe_ok", lang, uploads=deleted_uploads, pdfs=deleted_pdfs))
            st.rerun()