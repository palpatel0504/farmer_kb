import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "farmer.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS queries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        issue TEXT NOT NULL,
        solution TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()
