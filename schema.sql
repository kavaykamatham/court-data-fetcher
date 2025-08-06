CREATE TABLE IF NOT EXISTS queries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    case_type TEXT NOT NULL,
    case_number TEXT NOT NULL,
    case_year TEXT NOT NULL,
    status TEXT NOT NULL, -- 'SUCCESS' or 'ERROR'
    error_message TEXT,
    raw_response_html TEXT
);