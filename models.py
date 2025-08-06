import sqlite3

def init_db():
    conn = sqlite3.connect('court_queries.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY,
            case_type TEXT,
            case_number TEXT,
            case_year TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            response_html TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_query(case_type, case_number, case_year, response_html):
    conn = sqlite3.connect('court_queries.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO queries (case_type, case_number, case_year, response_html)
        VALUES (?, ?, ?, ?)
    ''', (case_type, case_number, case_year, response_html))
    conn.commit()
    conn.close()
