from flask import Flask, jsonify, request
from authentication import register_user, login_user, verify_token
from database import get_connection, create_tables, DATABASE_URL
import os

# Check whether the client has a valid token
def authenticate_request():

    token = request.headers.get("Authorization")

    if not token:
        return None

    return verify_token(token)

app = Flask(__name__)
create_tables()

# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to FindIt",
        "status": "Server is running successfully"
    })


# Server health check
@app.route("/health")
def health():
    return jsonify({
        "status": "Active",
        "server": "FindIt Flask Server"
    })


# User Registration
@app.route("/register", methods=["POST"])
def register():

    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not username or not email or not password:
        return jsonify({
            "message": "All fields are required!"
        }), 400

    if len(password) < 8:
        return jsonify({
            "message": "Password must contain at least 8 characters!"
        }), 400

    success, message = register_user(
        username, email, password
    )

    if success:
        return jsonify({"message": message}), 201

    return jsonify({"message": message}), 409

# Report a lost item
@app.route("/lost", methods=["POST"])
def report_lost():
    user = authenticate_request()

    if not user:
        return jsonify({"message": "Unauthorized access!"}), 401

    data = request.get_json(silent=True) or {}

    user_id = user["user_id"]
    item_name = data.get("item_name", "").strip()
    description = data.get("description", "").strip()
    location = data.get("location", "").strip()
    date = data.get("date", "")

    if not user_id or not item_name or not location or not date:
        return jsonify({"message": "Required fields are missing!"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        INSERT INTO lost_items
        (user_id, item_name, description, location, date)
        VALUES ({placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder})
    """, (user_id, item_name, description, location, date))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Lost item reported successfully!"
    }), 201


# Report a found item
@app.route("/found", methods=["POST"])
def report_found():
    user = authenticate_request()

    if not user:
        return jsonify({"message": "Unauthorized access!"}), 401

    data = request.get_json(silent=True) or {}

    user_id = user["user_id"]
    item_name = data.get("item_name", "").strip()
    description = data.get("description", "").strip()
    location = data.get("location", "").strip()
    date = data.get("date", "")

    if not user_id or not item_name or not location or not date:
        return jsonify({"message": "Required fields are missing!"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        INSERT INTO found_items
        (user_id, item_name, description, location, date)
        VALUES ({placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder})
    """, (user_id, item_name, description, location, date))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Found item reported successfully!"
    }), 201


# View all lost and found items

@app.route("/items", methods=["GET"])
def get_items():

    user = authenticate_request()

    if not user:
        return jsonify({
            "message": "Unauthorized access!"
        }), 401

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM lost_items")
    lost_items = [dict(row) for row in cursor.fetchall()]

    cursor.execute("SELECT * FROM found_items")
    found_items = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify({
        "lost_items": lost_items,
        "found_items": found_items
    }), 200
# User Login
@app.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({
            "message": "Please enter email and password."
        }), 400

    success, result = login_user(email, password)

    if success:
        return jsonify({
            "message": "Login successful!",
            "user": result["user"],
            "token": result["token"]
        }), 200

    return jsonify({
        "message": result
    }), 401

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
