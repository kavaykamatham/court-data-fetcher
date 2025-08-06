import sqlite3

DATABASE_NAME = 'queries.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database using the schema.sql file."""
    conn = get_db_connection()
    with open('schema.sql') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    print("Database initialized.")

def log_query(case_type, case_number, case_year, status, raw_html="", error_msg=""):
    """Logs a query and its result to the database."""
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO queries (case_type, case_number, case_year, status, raw_response_html, error_message) VALUES (?, ?, ?, ?, ?, ?)',
        (case_type, case_number, case_year, status, raw_html, error_msg)
    )
    conn.commit()
    conn.close()