SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS candidate_profile (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    full_name TEXT NOT NULL DEFAULT '',
    street TEXT NOT NULL DEFAULT '',
    postal_code TEXT NOT NULL DEFAULT '',
    city TEXT NOT NULL DEFAULT '',
    canton TEXT NOT NULL DEFAULT '',
    phone TEXT NOT NULL DEFAULT '',
    email TEXT NOT NULL DEFAULT '',
    birth_date TEXT NOT NULL DEFAULT '',
    nationality TEXT NOT NULL DEFAULT '',
    languages_json TEXT NOT NULL DEFAULT '[]',
    interests TEXT NOT NULL DEFAULT '',
    experience_summary TEXT NOT NULL DEFAULT '',
    career_goal TEXT NOT NULL DEFAULT '',
    base_motivation_text TEXT NOT NULL DEFAULT '',
    linkedin_url TEXT NOT NULL DEFAULT '',
    github_url TEXT NOT NULL DEFAULT '',
    portfolio_url TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_type TEXT NOT NULL CHECK (
        doc_type IN ('base_motivation', 'cv', 'grade_report', 'certificate', 'taster_report', 'other')
    ),
    original_filename TEXT NOT NULL,
    stored_filename TEXT NOT NULL UNIQUE,
    mime_type TEXT NOT NULL,
    file_size_bytes INTEGER NOT NULL,
    sha256_hash TEXT NOT NULL,
    extracted_text TEXT NOT NULL DEFAULT '',
    extraction_warning TEXT NOT NULL DEFAULT '',
    is_active INTEGER NOT NULL DEFAULT 1,
    is_default_attachment INTEGER NOT NULL DEFAULT 0,
    uploaded_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_documents_type ON documents(doc_type);
CREATE INDEX IF NOT EXISTS idx_documents_hash ON documents(sha256_hash);

CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    period_label TEXT NOT NULL,
    subject TEXT NOT NULL,
    grade_value REAL NOT NULL,
    scale_max REAL NOT NULL DEFAULT 6.0,
    notes TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS certificates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    issuer TEXT NOT NULL DEFAULT '',
    issue_date TEXT NOT NULL DEFAULT '',
    description TEXT NOT NULL DEFAULT '',
    document_id INTEGER,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS skills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL CHECK (
        category IN ('technical', 'soft_skill', 'language', 'tool', 'other')
    ),
    name TEXT NOT NULL,
    proficiency TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    address TEXT NOT NULL DEFAULT '',
    postal_code TEXT NOT NULL DEFAULT '',
    city TEXT NOT NULL DEFAULT '',
    canton TEXT NOT NULL DEFAULT '',
    language_region TEXT NOT NULL DEFAULT '',
    website TEXT NOT NULL DEFAULT '',
    contact_email TEXT NOT NULL DEFAULT '',
    role_title TEXT NOT NULL,
    specialization TEXT NOT NULL DEFAULT '',
    job_description TEXT NOT NULL DEFAULT '',
    requirements TEXT NOT NULL DEFAULT '',
    application_url TEXT NOT NULL DEFAULT '',
    application_method TEXT NOT NULL DEFAULT 'unknown' CHECK (
        application_method IN ('email', 'portal', 'unknown')
    ),
    deadline TEXT NOT NULL DEFAULT '',
    source_url TEXT NOT NULL DEFAULT '',
    dedup_key TEXT NOT NULL UNIQUE,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_companies_canton ON companies(canton);
CREATE INDEX IF NOT EXISTS idx_companies_region ON companies(language_region);

CREATE TABLE IF NOT EXISTS motivation_letters (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER NOT NULL,
    base_document_id INTEGER,
    subject_line TEXT NOT NULL DEFAULT '',
    letter_body TEXT NOT NULL,
    company_focus_notes TEXT NOT NULL DEFAULT '',
    verification_notes TEXT NOT NULL DEFAULT '',
    model_used TEXT NOT NULL DEFAULT '',
    pdf_path TEXT NOT NULL DEFAULT '',
    version INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE,
    FOREIGN KEY (base_document_id) REFERENCES documents(id) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS idx_letters_company ON motivation_letters(company_id);

CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER NOT NULL,
    letter_id INTEGER,
    status TEXT NOT NULL DEFAULT 'draft' CHECK (
        status IN (
            'draft',
            'awaiting_confirmation',
            'sent',
            'response_received',
            'interview',
            'rejected',
            'withdrawn'
        )
    ),
    channel TEXT NOT NULL DEFAULT 'email' CHECK (channel IN ('email', 'portal')),
    idempotency_key TEXT NOT NULL UNIQUE,
    user_confirmed INTEGER NOT NULL DEFAULT 0,
    attachments_json TEXT NOT NULL DEFAULT '[]',
    external_message_id TEXT NOT NULL DEFAULT '',
    sent_at TEXT NOT NULL DEFAULT '',
    response_date TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE,
    FOREIGN KEY (letter_id) REFERENCES motivation_letters(id) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS idx_applications_status ON applications(status);

CREATE TABLE IF NOT EXISTS app_settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL DEFAULT '',
    details TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS professions_catalog (
    code TEXT PRIMARY KEY,
    level TEXT NOT NULL DEFAULT 'EFZ/AFC',
    title_de TEXT NOT NULL,
    title_it TEXT NOT NULL DEFAULT '',
    title_ru TEXT NOT NULL DEFAULT '',
    keywords TEXT NOT NULL DEFAULT '',
    official_url TEXT NOT NULL DEFAULT '',
    source TEXT NOT NULL DEFAULT 'seed',
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
"""