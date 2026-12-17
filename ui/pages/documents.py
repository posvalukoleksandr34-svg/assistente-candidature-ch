from __future__ import annotations

import streamlit as st

from config.settings import (
    ALLOWED_UPLOAD_EXTENSIONS,
    DEFAULT_UI_LANGUAGE,
    MAX_UPLOAD_SIZE_MB,
    UPLOADS_DIR,
)
from core.document_parser import extract_text_from_bytes
from core.security import (
    resolve_safe_path,
    sanitize_filename,
    save_uploaded_file,
    secure_delete_file,
    validate_upload,
)
from database.repositories import AuditRepository, DocumentRepository, ProfileRepository
from ui.i18n import get_doc_type_labels, t


def render_documents_page(lang: str = DEFAULT_UI_LANGUAGE) -> None:
    st.title(t("docs.title", lang))
    st.caption(
        t(
            "docs.caption",
            lang,
            formats=", ".join(sorted(ALLOWED_UPLOAD_EXTENSIONS)),
            max_mb=MAX_UPLOAD_SIZE_MB,
        )
    )

    doc_repo = DocumentRepository()
    profile_repo = ProfileRepository()
    audit_repo = AuditRepository()
    doc_labels = get_doc_type_labels(lang)

    st.subheader(t("docs.sec_upload", lang))
    with st.form("upload_document_form", clear_on_submit=True):
        uploaded_file = st.file_uploader(
            t("docs.file_label", lang),
            type=[ext.lstrip(".") for ext in sorted(ALLOWED_UPLOAD_EXTENSIONS)],
        )
        c1, c2 = st.columns(2)
        with c1:
            doc_type = st.selectbox(
                t("docs.type_label", lang),
                options=list(doc_labels.keys()),
                format_func=lambda k: doc_labels[k],
            )
        with c2:
            is_default_attachment = st.checkbox(
                t("docs.default_attach", lang),
                value=(doc_type in ("cv", "grade_report", "certificate")),
            )

        if st.form_submit_button(t("docs.upload_btn", lang), type="primary"):
            if uploaded_file is None:
                st.warning(t("docs.warn_select_file", lang))
            else:
                raw_bytes = uploaded_file.getvalue()
                original_name = sanitize_filename(uploaded_file.name)
                try:
                    ext, sha256_hash = validate_upload(original_name, raw_bytes)
                except ValueError as exc:
                    st.error(str(exc))
                else:
                    existing = doc_repo.find_by_hash(sha256_hash)
                    if existing:
                        st.warning(t("docs.warn_duplicate", lang, name=existing["original_filename"]))
                    else:
                        try:
                            stored_filename, sha256_hash, ext = save_uploaded_file(
                                original_name, raw_bytes, UPLOADS_DIR
                            )
                            parse_result = extract_text_from_bytes(raw_bytes, ext)
                            doc_id = doc_repo.add(
                                doc_type=doc_type,
                                original_filename=original_name,
                                stored_filename=stored_filename,
                                mime_type=uploaded_file.type or "application/octet-stream",
                                file_size_bytes=len(raw_bytes),
                                sha256_hash=sha256_hash,
                                extracted_text=parse_result.text,
                                extraction_warning=parse_result.warning,
                                is_default_attachment=is_default_attachment,
                            )
                            audit_repo.log("upload", "document", str(doc_id), doc_type)
                            st.success(t("docs.saved_ok", lang, name=original_name))
                            if parse_result.warning:
                                st.info(parse_result.warning)
                            st.rerun()
                        except Exception as exc:
                            st.error(t("docs.save_error", lang, err=exc))

    st.divider()
    st.subheader(t("docs.sec_list", lang))
    docs = doc_repo.list_all()
    if not docs:
        st.info(t("docs.empty", lang))
        return

    for doc in docs:
        type_label = doc_labels.get(doc["doc_type"], doc["doc_type"])
        size_kb = doc["file_size_bytes"] / 1024.0
        header = f"{doc['original_filename']} — {type_label} ({size_kb:.1f} KB)"
        with st.expander(header):
            c1, c2, c3 = st.columns([2, 2, 2])
            with c1:
                st.write(f"**{t('docs.uploaded_at', lang)}:** {doc['uploaded_at']}")
                st.write(f"**SHA-256:** `{doc['sha256_hash'][:16]}…`")
            with c2:
                new_active = st.checkbox(
                    t("docs.active_ai", lang),
                    value=bool(doc["is_active"]),
                    key=f"doc_active_{doc['id']}",
                )
                new_attach = st.checkbox(
                    t("docs.default_attach_short", lang),
                    value=bool(doc["is_default_attachment"]),
                    key=f"doc_attach_{doc['id']}",
                )
                if st.button(t("docs.save_flags_btn", lang), key=f"doc_save_{doc['id']}"):
                    doc_repo.update_flags(doc["id"], new_active, new_attach)
                    audit_repo.log("update", "document", str(doc["id"]), "Flags updated")
                    st.success(t("docs.flags_saved_ok", lang))
                    st.rerun()
            with c3:
                try:
                    file_path = resolve_safe_path(UPLOADS_DIR, doc["stored_filename"])
                    if file_path.exists():
                        st.download_button(
                            label=t("docs.download_btn", lang),
                            data=file_path.read_bytes(),
                            file_name=doc["original_filename"],
                            mime=doc["mime_type"],
                            key=f"doc_dl_{doc['id']}",
                        )
                    else:
                        st.warning(t("docs.missing_file", lang))
                except ValueError:
                    st.error(t("docs.invalid_path", lang))

                if doc["doc_type"] == "base_motivation" and doc["extracted_text"]:
                    if st.button(
                        t("docs.use_as_base_btn", lang),
                        key=f"doc_use_base_{doc['id']}",
                    ):
                        profile_repo.update_base_motivation(doc["extracted_text"])
                        audit_repo.log(
                            "update",
                            "candidate_profile",
                            "1",
                            f"Base motivation loaded from document #{doc['id']}",
                        )
                        st.success(t("docs.used_as_base_ok", lang))

                if st.button(t("docs.delete_btn", lang), key=f"doc_del_{doc['id']}"):
                    removed = doc_repo.delete(doc["id"])
                    if removed:
                        try:
                            target = resolve_safe_path(UPLOADS_DIR, removed["stored_filename"])
                            secure_delete_file(target, UPLOADS_DIR)
                        except ValueError:
                            pass
                        audit_repo.log("delete", "document", str(doc["id"]))
                        st.success(t("docs.deleted_ok", lang))
                        st.rerun()

            if doc.get("extraction_warning"):
                st.warning(doc["extraction_warning"])
            if doc.get("extracted_text"):
                st.text_area(
                    t("docs.preview_label", lang),
                    value=doc["extracted_text"][:5000],
                    height=180,
                    disabled=True,
                    key=f"doc_preview_{doc['id']}",
                )