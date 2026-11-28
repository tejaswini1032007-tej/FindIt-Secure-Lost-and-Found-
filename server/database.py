import sqlite3
import os
from pathlib import Path

# Project database path
BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = os.environ.get(
    "DATABASE_PATH",
    str(BASE_DIR / "database" / "findit.db")
)

# Connect to the database
def get_connection():
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row

    return conn

# Create database tables
def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    # Lost items table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS lost_items (
        item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        item_name TEXT NOT NULL,
        description TEXT,
        location TEXT,
        date TEXT,
        status TEXT DEFAULT 'Lost',
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
    """)

    # Found items table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS found_items (
        found_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        item_name TEXT NOT NULL,
        description TEXT,
        location TEXT,
        date TEXT,
        status TEXT DEFAULT 'Available',
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
    """)

    # Tokens table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tokens (
        token TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    )
    """)

    conn.commit()
    conn.close()

    print("FindIt database tables created successfully!")


if __name__ == "__main__":
    create_tables()
