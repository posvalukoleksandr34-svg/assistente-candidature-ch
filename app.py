from __future__ import annotations

import streamlit as st

from config.logging_config import setup_logging
from config.settings import DEFAULT_UI_LANGUAGE, UI_LANGUAGES, ensure_directories
from database.db import init_db
from database.repositories import MetricsRepository, ProfessionCatalogRepository, SettingsRepository
from services.profession_catalog import (
    build_profession_picker_data,
    ensure_seed_loaded,
    format_profession_option,
    resolve_selection,
)
from ui.i18n import NAV_KEYS, normalize_lang, t
from ui.pages.documents import render_documents_page
from ui.pages.profile import render_profile_page
from ui.pages.settings import render_settings_page


def bootstrap() -> None:
    ensure_directories()
    setup_logging()
    init_db()
    ensure_seed_loaded()


def _init_session_preferences(settings_repo: SettingsRepository) -> None:
    if "sidebar_ui_lang" not in st.session_state:
        st.session_state["sidebar_ui_lang"] = normalize_lang(
            settings_repo.get("ui_language", DEFAULT_UI_LANGUAGE)
        )

    lang = normalize_lang(st.session_state["sidebar_ui_lang"])
    if "sidebar_profession_input" not in st.session_state:
        saved_code = settings_repo.get("target_profession_code", "")
        saved_label = settings_repo.get("target_profession_label", "")
        if saved_code and saved_code != "custom":
            row = ProfessionCatalogRepository().get_by_code(saved_code)
            st.session_state["sidebar_profession_input"] = (
                format_profession_option(row, lang) if row else (saved_label or None)
            )
        elif saved_code == "custom" and saved_label:
            st.session_state["sidebar_profession_input"] = saved_label
        else:
            st.session_state["sidebar_profession_input"] = None


def _save_ui_language() -> None:
    new_lang = normalize_lang(st.session_state["sidebar_ui_lang"])
    settings_repo = SettingsRepository()
    settings_repo.set("ui_language", new_lang)

    saved_code = settings_repo.get("target_profession_code", "")
    if saved_code and saved_code != "custom":
        row = ProfessionCatalogRepository().get_by_code(saved_code)
        if row:
            new_label = format_profession_option(row, new_lang)
            st.session_state["sidebar_profession_input"] = new_label
            settings_repo.set("target_profession_label", new_label)


def _save_profession() -> None:
    raw = st.session_state.get("sidebar_profession_input")
    settings_repo = SettingsRepository()
    if not raw:
        settings_repo.set("target_profession_code", "")
        settings_repo.set("target_profession_label", "")
        return

    lang = normalize_lang(st.session_state.get("sidebar_ui_lang", DEFAULT_UI_LANGUAGE))
    _, label_to_row = build_profession_picker_data(lang)
    code, clean_label = resolve_selection(str(raw), label_to_row)
    settings_repo.set("target_profession_code", code)
    settings_repo.set("target_profession_label", clean_label)


def _render_dashboard_preview(lang: str, active_profession: str) -> None:
    st.title(t("dashboard.title", lang))
    if active_profession:
        st.caption(t("dashboard.active_target", lang, profession=active_profession))
    else:
        st.warning(t("dashboard.no_target_hint", lang))

    counts = MetricsRepository().get_counts()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t("dashboard.companies", lang), counts["companies"])
    c2.metric(t("dashboard.letters", lang), counts["letters"])
    c3.metric(t("dashboard.awaiting", lang), counts["awaiting_confirmation"])
    c4.metric(t("dashboard.sent", lang), counts["sent"])

    c5, c6, c7, c8 = st.columns(4)
    c5.metric(t("dashboard.documents", lang), counts["documents"])
    c6.metric(t("dashboard.responses", lang), counts["responses"])
    c7.metric(t("dashboard.interviews", lang), counts["interviews"])
    c8.metric(t("dashboard.rejected", lang), counts["rejected"])

    st.info(t("dashboard.preview_notice", lang))


def _render_stage_notice(title: str, stage: str, details: str) -> None:
    st.title(title)
    st.info(f"**{stage}** — {details}")


def main() -> None:
    bootstrap()
    settings_repo = SettingsRepository()
    _init_session_preferences(settings_repo)

    lang = normalize_lang(st.session_state["sidebar_ui_lang"])
    st.set_page_config(
        page_title=t("app.page_title", lang),
        page_icon="🇨🇭",
        layout="wide",
    )

    prof_options, _ = build_profession_picker_data(lang)

    with st.sidebar:
        st.markdown("## AI Bewerbung Assistant")
        st.caption(t("app.sidebar_subtitle", lang))

        st.selectbox(
            t("app.lang_label", lang),
            options=list(UI_LANGUAGES.keys()),
            format_func=lambda code: UI_LANGUAGES[code],
            key="sidebar_ui_lang",
            on_change=_save_ui_language,
        )

        st.selectbox(
            t("app.profession_label", lang),
            options=prof_options,
            index=None,
            placeholder=t("app.profession_placeholder", lang),
            accept_new_options=True,
            key="sidebar_profession_input",
            on_change=_save_profession,
        )

        st.divider()
        selected_key = st.radio(
            "Navigation",
            options=NAV_KEYS,
            format_func=lambda key: t(f"nav.{key}", lang),
            label_visibility="collapsed",
        )
        st.divider()
        st.caption(t("app.sidebar_footer", lang))

    active_profession = str(st.session_state.get("sidebar_profession_input") or "").strip()
    display_profession = active_profession or t("app.profession_not_selected", lang)

    if selected_key == "dashboard":
        _render_dashboard_preview(lang, active_profession)
    elif selected_key == "profile":
        render_profile_page(lang=lang, active_profession=active_profession)
    elif selected_key == "documents":
        render_documents_page(lang=lang)
    elif selected_key == "search":
        _render_stage_notice(
            t("stage.search_title", lang),
            t("stage.search_label", lang),
            t("stage.search_details", lang, profession=display_profession),
        )
    elif selected_key == "letters":
        _render_stage_notice(
            t("stage.letters_title", lang),
            t("stage.letters_label", lang),
            t("stage.letters_details", lang, profession=display_profession),
        )
    elif selected_key == "applications":
        _render_stage_notice(
            t("stage.applications_title", lang),
            t("stage.applications_label", lang),
            t("stage.applications_details", lang),
        )
    elif selected_key == "settings":
        render_settings_page(lang=lang, active_profession=active_profession)


if __name__ == "__main__":
    main()