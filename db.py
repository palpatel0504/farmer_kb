import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "farmer.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS queries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        issue TEXT NOT NULL,
        solution TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()
