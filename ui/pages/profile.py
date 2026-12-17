from __future__ import annotations

from datetime import date
from typing import Optional

import streamlit as st
from pydantic import ValidationError

from config.settings import DEFAULT_UI_LANGUAGE, SWISS_CANTONS, get_canton_label
from core.validators import CertificateInput, GradeInput, ProfileInput, SkillInput
from database.repositories import (
    AuditRepository,
    CertificateRepository,
    DocumentRepository,
    GradeRepository,
    ProfileRepository,
    SkillRepository,
)
from services.profession_catalog import COMMON_SKILLS
from ui.i18n import PROFICIENCY_LEVELS, get_proficiency_label, get_skill_categories, t


def _parse_iso_date(value: str) -> Optional[date]:
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def render_profile_page(
    lang: str = DEFAULT_UI_LANGUAGE,
    active_profession: str = "",
) -> None:
    st.title(t("profile.title", lang))
    st.caption(t("profile.caption", lang))
    if active_profession:
        st.info(t("profile.active_profession", lang, profession=active_profession))

    profile_repo = ProfileRepository()
    grade_repo = GradeRepository()
    cert_repo = CertificateRepository()
    skill_repo = SkillRepository()
    doc_repo = DocumentRepository()
    audit_repo = AuditRepository()
    skill_cats = get_skill_categories(lang)

    tab_main, tab_grades, tab_certs, tab_skills = st.tabs(
        [
            t("profile.tab_main", lang),
            t("profile.tab_grades", lang),
            t("profile.tab_certs", lang),
            t("profile.tab_skills", lang),
        ]
    )

    with tab_main:
        current = profile_repo.get()
        canton_codes = list(SWISS_CANTONS.keys())
        canton_labels = [get_canton_label(code, lang) for code in canton_codes]
        label_to_canton = dict(zip(canton_labels, canton_codes))
        current_canton = current.get("canton", "")
        canton_index = canton_codes.index(current_canton) if current_canton in canton_codes else None

        existing_langs = ", ".join(current.get("languages", []))
        parsed_birth = _parse_iso_date(current.get("birth_date", ""))

        with st.form("profile_main_form"):
            st.subheader(t("profile.sec_contact", lang))
            col1, col2 = st.columns(2)
            with col1:
                full_name = st.text_input(t("profile.full_name", lang), value=current.get("full_name", ""))
                street = st.text_input(t("profile.street", lang), value=current.get("street", ""))
                postal_code = st.text_input(
                    t("profile.postal_code", lang),
                    value=current.get("postal_code", ""),
                    max_chars=4,
                )
                city = st.text_input(t("profile.city", lang), value=current.get("city", ""))
                selected_canton_label = st.selectbox(
                    t("profile.canton", lang),
                    options=canton_labels,
                    index=canton_index,
                    placeholder=t("profile.search_canton_placeholder", lang),
                )
                canton = label_to_canton.get(selected_canton_label, "") if selected_canton_label else ""
            with col2:
                email = st.text_input(t("profile.email", lang), value=current.get("email", ""))
                phone = st.text_input(t("profile.phone", lang), value=current.get("phone", ""))
                birth_date_val = st.date_input(
                    t("profile.birth_date", lang),
                    value=parsed_birth,
                    min_value=date(1970, 1, 1),
                    max_value=date.today(),
                    format="DD.MM.YYYY",
                )
                nationality = st.text_input(t("profile.nationality", lang), value=current.get("nationality", ""))
                languages_raw = st.text_input(t("profile.languages", lang), value=existing_langs)

            st.subheader(t("profile.sec_links", lang))
            l1, l2, l3 = st.columns(3)
            with l1:
                github_url = st.text_input(t("profile.github", lang), value=current.get("github_url", ""))
            with l2:
                linkedin_url = st.text_input(t("profile.linkedin", lang), value=current.get("linkedin_url", ""))
            with l3:
                portfolio_url = st.text_input(t("profile.portfolio", lang), value=current.get("portfolio_url", ""))

            st.subheader(t("profile.sec_experience", lang))
            experience_summary = st.text_area(
                t("profile.experience", lang),
                value=current.get("experience_summary", ""),
                height=130,
                help=t("profile.experience_help", lang),
            )
            interests = st.text_area(
                t("profile.interests", lang),
                value=current.get("interests", ""),
                height=100,
            )
            career_goal = st.text_area(
                t("profile.career_goal", lang),
                value=current.get("career_goal", ""),
                height=100,
            )

            st.subheader(t("profile.sec_base_letter", lang))
            base_motivation_text = st.text_area(
                t("profile.base_letter", lang),
                value=current.get("base_motivation_text", ""),
                height=260,
                help=t("profile.base_letter_help", lang),
            )

            if st.form_submit_button(t("profile.save_btn", lang), type="primary"):
                languages_list = [item.strip() for item in languages_raw.split(",") if item.strip()]
                try:
                    validated = ProfileInput(
                        full_name=full_name,
                        street=street,
                        postal_code=postal_code,
                        city=city,
                        canton=canton,
                        phone=phone,
                        email=email,
                        birth_date=birth_date_val.isoformat() if birth_date_val else "",
                        nationality=nationality,
                        languages=languages_list,
                        interests=interests,
                        experience_summary=experience_summary,
                        career_goal=career_goal,
                        base_motivation_text=base_motivation_text,
                        linkedin_url=linkedin_url,
                        github_url=github_url,
                        portfolio_url=portfolio_url,
                    )
                    profile_repo.upsert(validated.model_dump())
                    audit_repo.log("update", "candidate_profile", "1", "Profile updated")
                    st.success(t("profile.saved_ok", lang))
                    st.rerun()
                except ValidationError as exc:
                    for err in exc.errors():
                        field_name = ".".join(str(x) for x in err["loc"])
                        st.error(t("profile.validation_error", lang, field=field_name, msg=err["msg"]))

    with tab_grades:
        st.subheader(t("profile.sec_grades", lang))
        with st.form("add_grade_form", clear_on_submit=True):
            c1, c2, c3, c4 = st.columns([2, 2, 1, 2])
            with c1:
                period_label = st.text_input(t("profile.grade_period", lang))
            with c2:
                subject = st.text_input(t("profile.grade_subject", lang))
            with c3:
                grade_value = st.number_input(
                    t("profile.grade_value", lang),
                    min_value=1.0,
                    max_value=6.0,
                    value=5.0,
                    step=0.25,
                )
            with c4:
                notes = st.text_input(t("profile.grade_notes", lang))
            if st.form_submit_button(t("profile.grade_add_btn", lang), type="primary"):
                try:
                    validated_grade = GradeInput(
                        period_label=period_label,
                        subject=subject,
                        grade_value=grade_value,
                        scale_max=6.0,
                        notes=notes,
                    )
                    gid = grade_repo.add(**validated_grade.model_dump())
                    audit_repo.log("create", "grade", str(gid), f"{validated_grade.subject}: {validated_grade.grade_value}")
                    st.success(t("profile.grade_saved_ok", lang))
                    st.rerun()
                except ValidationError as exc:
                    st.error(t("profile.check_input", lang, msg=exc.errors()[0]["msg"]))

        grades = grade_repo.list_all()
        if not grades:
            st.info(t("profile.grade_empty", lang))
        else:
            avg_all = sum(g["grade_value"] for g in grades) / len(grades)
            st.metric(t("profile.grade_avg", lang), f"{avg_all:.2f}")
            for grade in grades:
                row_cols = st.columns([2.2, 2, 1, 2.3, 0.9])
                row_cols[0].write(grade["period_label"])
                row_cols[1].write(f"**{grade['subject']}**")
                row_cols[2].write(f"{grade['grade_value']:.2f}")
                row_cols[3].write(grade["notes"] or "–")
                if row_cols[4].button(t("profile.delete_btn", lang), key=f"del_grade_{grade['id']}"):
                    grade_repo.delete(grade["id"])
                    audit_repo.log("delete", "grade", str(grade["id"]))
                    st.rerun()

    with tab_certs:
        st.subheader(t("profile.sec_certs", lang))
        all_docs = doc_repo.list_all()
        doc_options = {0: t("profile.cert_no_file", lang)}
        for d in all_docs:
            doc_options[d["id"]] = f"{d['original_filename']} (#{d['id']})"

        with st.form("add_cert_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                title = st.text_input(t("profile.cert_title", lang))
                issuer = st.text_input(t("profile.cert_issuer", lang))
            with c2:
                issue_date = st.text_input(t("profile.cert_date", lang))
                linked_doc = st.selectbox(
                    t("profile.cert_link_doc", lang),
                    options=list(doc_options.keys()),
                    format_func=lambda doc_id: doc_options[doc_id],
                )
            description = st.text_area(t("profile.cert_desc", lang), height=80)
            if st.form_submit_button(t("profile.cert_add_btn", lang), type="primary"):
                try:
                    validated_cert = CertificateInput(
                        title=title,
                        issuer=issuer,
                        issue_date=issue_date,
                        description=description,
                        document_id=None if linked_doc == 0 else linked_doc,
                    )
                    cid = cert_repo.add(**validated_cert.model_dump())
                    audit_repo.log("create", "certificate", str(cid), validated_cert.title)
                    st.success(t("profile.cert_saved_ok", lang))
                    st.rerun()
                except ValidationError as exc:
                    st.error(t("profile.check_input", lang, msg=exc.errors()[0]["msg"]))

        certs = cert_repo.list_all()
        if not certs:
            st.info(t("profile.cert_empty", lang))
        else:
            for cert in certs:
                with st.expander(f"{cert['title']} ({cert['issue_date'] or t('profile.cert_no_date', lang)})"):
                    st.write(f"**{t('profile.cert_issuer_label', lang)}:** {cert['issuer'] or '–'}")
                    st.write(f"**{t('profile.cert_desc_label', lang)}:** {cert['description'] or '–'}")
                    st.write(f"**{t('profile.cert_file_label', lang)}:** {cert.get('document_filename') or '–'}")
                    if st.button(t("profile.cert_delete_btn", lang), key=f"del_cert_{cert['id']}"):
                        cert_repo.delete(cert["id"])
                        audit_repo.log("delete", "certificate", str(cert["id"]))
                        st.rerun()

    with tab_skills:
        st.subheader(t("profile.sec_skills", lang))
        with st.form("add_skill_form", clear_on_submit=True):
            c1, c2, c3 = st.columns([1.5, 2.2, 1.5])
            with c1:
                category = st.selectbox(
                    t("profile.skill_cat", lang),
                    options=list(skill_cats.keys()),
                    format_func=lambda k: skill_cats[k],
                )
            with c2:
                skill_name = st.selectbox(
                    t("profile.skill_name", lang),
                    options=COMMON_SKILLS,
                    index=None,
                    placeholder=t("profile.skill_placeholder", lang),
                    accept_new_options=True,
                )
            with c3:
                proficiency = st.selectbox(
                    t("profile.skill_level", lang),
                    options=list(PROFICIENCY_LEVELS),
                    index=None,
                    placeholder=t("profile.skill_level_placeholder", lang),
                    format_func=lambda v: get_proficiency_label(v, lang),
                )
            skill_notes = st.text_input(t("profile.skill_notes", lang))
            if st.form_submit_button(t("profile.skill_add_btn", lang), type="primary"):
                try:
                    validated_skill = SkillInput(
                        category=category,
                        name=(skill_name or "").strip(),
                        proficiency=proficiency or "",
                        notes=skill_notes,
                    )
                    sid = skill_repo.add(**validated_skill.model_dump())
                    audit_repo.log("create", "skill", str(sid), validated_skill.name)
                    st.success(t("profile.skill_saved_ok", lang))
                    st.rerun()
                except ValidationError as exc:
                    st.error(t("profile.check_input", lang, msg=exc.errors()[0]["msg"]))

        skills = skill_repo.list_all()
        if not skills:
            st.info(t("profile.skill_empty", lang))
        else:
            for skill in skills:
                cols = st.columns([1.8, 2, 1.6, 2.3, 0.9])
                cols[0].write(skill_cats.get(skill["category"], skill["category"]))
                cols[1].write(f"**{skill['name']}**")
                cols[2].write(get_proficiency_label(skill["proficiency"], lang) if skill["proficiency"] else "–")
                cols[3].write(skill["notes"] or "–")
                if cols[4].button(t("profile.delete_btn", lang), key=f"del_skill_{skill['id']}"):
                    skill_repo.delete(skill["id"])
                    audit_repo.log("delete", "skill", str(skill["id"]))
                    st.rerun()