
import sqlite3
import os
from pathlib import Path

import psycopg2
from psycopg2.extras import RealDictCursor

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_URL = os.environ.get("DATABASE_URL")

DATABASE_PATH = os.environ.get(
    "DATABASE_PATH",
    str(BASE_DIR / "database" / "findit.db")
)

def get_connection():

    if DATABASE_URL:
        conn = psycopg2.connect(
            DATABASE_URL,
            cursor_factory=RealDictCursor
        )
        return conn

    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    if DATABASE_URL:
        id_type = "SERIAL PRIMARY KEY"
    else:
        id_type = "INTEGER PRIMARY KEY AUTOINCREMENT"

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS users (
        user_id {id_type},
        username TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS lost_items (
        item_id {id_type},
        user_id INTEGER,
        item_name TEXT NOT NULL,
        description TEXT,
        location TEXT,
        date TEXT,
        status TEXT DEFAULT 'Lost',
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
    """)

    cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS found_items (
        found_id {id_type},
        user_id INTEGER,
        item_name TEXT NOT NULL,
        description TEXT,
        location TEXT,
        date TEXT,
        status TEXT DEFAULT 'Available',
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tokens (
        token TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()

    print("FindIt database tables created successfully!")


if __name__ == "__main__":
    create_tables()
