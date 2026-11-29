
import secrets
import sqlite3
import psycopg2

from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection, DATABASE_URL


# Register a new user
def register_user(username, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        hashed_password = generate_password_hash(password)

        placeholder = "%s" if DATABASE_URL else "?"

        cursor.execute(f"""
            INSERT INTO users (username, email, password)
            VALUES ({placeholder}, {placeholder}, {placeholder})
        """, (username, email, hashed_password))

        conn.commit()
        return True, "Registration successful!"

    except (sqlite3.IntegrityError, psycopg2.IntegrityError):
        conn.rollback()
        return False, "Email already registered!"

    except Exception:
        conn.rollback()
        return False, "Registration failed!"

    finally:
        cursor.close()
        conn.close()


# Login user and generate security token
def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        placeholder = "%s" if DATABASE_URL else "?"

        cursor.execute(
            f"SELECT * FROM users WHERE email = {placeholder}",
            (email,)
        )

        user = cursor.fetchone()

        if user and check_password_hash(user["password"], password):

            token = secrets.token_urlsafe(32)

            cursor.execute(f"""
                INSERT INTO tokens (token, user_id)
                VALUES ({placeholder}, {placeholder})
            """, (token, user["user_id"]))

            conn.commit()

            user_data = {
                "user_id": user["user_id"],
                "username": user["username"],
                "email": user["email"]
            }

            return True, {
                "user": user_data,
                "token": token
            }

        return False, "Invalid email or password!"

    finally:
        cursor.close()
        conn.close()


# Verify security token
def verify_token(token):

    if not token:
        return None

    conn = get_connection()
    cursor = conn.cursor()

    try:
        placeholder = "%s" if DATABASE_URL else "?"

        cursor.execute(f"""
            SELECT users.user_id, users.username, users.email
            FROM tokens
            JOIN users ON tokens.user_id = users.user_id
            WHERE tokens.token = {placeholder}
        """, (token,))

        user = cursor.fetchone()

        if user:
            return {
                "user_id": user["user_id"],
                "username": user["username"],
                "email": user["email"]
            }

        return None

    finally:
        cursor.close()
        conn.close()
