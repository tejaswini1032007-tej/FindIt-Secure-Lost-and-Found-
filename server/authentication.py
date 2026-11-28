
import secrets
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection


# Register a new user
def register_user(username, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        hashed_password = generate_password_hash(password)

        cursor.execute("""
            INSERT INTO users (username, email, password)
            VALUES (?, ?, ?)
        """, (username, email, hashed_password))

        conn.commit()
        return True, "Registration successful!"

    except Exception as e:
        if "UNIQUE constraint failed" in str(e):
            return False, "Email already registered!"

        return False, "Registration failed!"

    finally:
        conn.close()


# Login user and generate security token
def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()

        if user and check_password_hash(user["password"], password):

            # Generate a unique token
            token = secrets.token_urlsafe(32)

            # Store token in database
            cursor.execute("""
                INSERT INTO tokens (token, user_id)
                VALUES (?, ?)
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
        conn.close()

# Verify security token
def verify_token(token):

    if not token:
        return None

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT users.user_id, users.username, users.email
        FROM tokens
        JOIN users ON tokens.user_id = users.user_id
        WHERE tokens.token = ?
    """, (token,))

    user = cursor.fetchone()
    conn.close()

    if user:
        return {
            "user_id": user["user_id"],
            "username": user["username"],
            "email": user["email"]
        }

    return None        
