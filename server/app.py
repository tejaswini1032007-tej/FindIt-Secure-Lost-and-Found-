
from flask import Flask, jsonify, request, send_from_directory
from authentication import register_user, login_user, verify_token
from database import get_connection, create_tables, DATABASE_URL
from werkzeug.utils import secure_filename

import os
import uuid


app = Flask(__name__)

# Image upload configuration
UPLOAD_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "uploads"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Check whether the client has a valid token
def authenticate_request():

    token = request.headers.get("Authorization")

    if not token:
        return None

    return verify_token(token)


# Create database tables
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
        return jsonify({
            "message": "Unauthorized access!"
        }), 401

    user_id = user["user_id"]

    item_name = request.form.get("item_name", "").strip()
    description = request.form.get("description", "").strip()
    location = request.form.get("location", "").strip()
    date = request.form.get("date", "")
    print("DEBUG FORM DATA:", request.form.to_dict())
    print("DEBUG FILES:", request.files.keys())

    image = request.files.get("image")
    image_path = None

    if not item_name or not location or not date:
        return jsonify({
            "message": "Required fields are missing!"
        }), 400

    if image and image.filename:

        if not allowed_file(image.filename):
            return jsonify({
                "message": "Invalid image format!"
            }), 400

        filename = secure_filename(image.filename)

        unique_filename = (
            f"lost_{user_id}_{uuid.uuid4().hex}_{filename}"
        )

        image.save(
            os.path.join(UPLOAD_FOLDER, unique_filename)
        )

        image_path = unique_filename

    conn = get_connection()
    cursor = conn.cursor()

    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        INSERT INTO lost_items
        (user_id, item_name, description, location, date, image_path)
        VALUES ({placeholder}, {placeholder}, {placeholder},
                {placeholder}, {placeholder}, {placeholder})
    """, (
        user_id,
        item_name,
        description,
        location,
        date,
        image_path
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Lost item reported successfully!"
    }), 201


# Report a found item
@app.route("/found", methods=["POST"])
def report_found():

    user = authenticate_request()

    if not user:
        return jsonify({
            "message": "Unauthorized access!"
        }), 401

    user_id = user["user_id"]

    item_name = request.form.get("item_name", "").strip()
    description = request.form.get("description", "").strip()
    location = request.form.get("location", "").strip()
    date = request.form.get("date", "")

    image = request.files.get("image")
    image_path = None

    if not item_name or not location or not date:
        return jsonify({
            "message": "Required fields are missing!"
        }), 400

    if image and image.filename:

        if not allowed_file(image.filename):
            return jsonify({
                "message": "Invalid image format!"
            }), 400

        filename = secure_filename(image.filename)

        unique_filename = (
            f"found_{user_id}_{uuid.uuid4().hex}_{filename}"
        )

        image.save(
            os.path.join(UPLOAD_FOLDER, unique_filename)
        )

        image_path = unique_filename

    conn = get_connection()
    cursor = conn.cursor()

    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        INSERT INTO found_items
        (user_id, item_name, description, location, date, image_path)
        VALUES ({placeholder}, {placeholder}, {placeholder},
                {placeholder}, {placeholder}, {placeholder})
    """, (
        user_id,
        item_name,
        description,
        location,
        date,
        image_path
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Found item reported successfully!"
    }), 201


# Delete a lost item
@app.route("/lost/<int:item_id>", methods=["DELETE"])
def delete_lost_item(item_id):

    user = authenticate_request()

    if not user:
        return jsonify({"message": "Unauthorized access!"}), 401

    conn = get_connection()
    cursor = conn.cursor()
    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        SELECT image_path FROM lost_items
        WHERE item_id = {placeholder} AND user_id = {placeholder}
    """, (item_id, user["user_id"]))

    item = cursor.fetchone()

    if not item:
        cursor.close()
        conn.close()
        return jsonify({"message": "Item not found or unauthorized!"}), 404

    image_path = item["image_path"]

    cursor.execute(f"""
        DELETE FROM lost_items
        WHERE item_id = {placeholder} AND user_id = {placeholder}
    """, (item_id, user["user_id"]))

    conn.commit()
    cursor.close()
    conn.close()

    if image_path:
        image_file = os.path.join(UPLOAD_FOLDER, os.path.basename(image_path))
        if os.path.isfile(image_file):
            os.remove(image_file)

    return jsonify({"message": "Lost item deleted successfully!"}), 200


# Delete a found item
@app.route("/found/<int:found_id>", methods=["DELETE"])
def delete_found_item(found_id):

    user = authenticate_request()

    if not user:
        return jsonify({"message": "Unauthorized access!"}), 401

    conn = get_connection()
    cursor = conn.cursor()
    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        SELECT image_path FROM found_items
        WHERE found_id = {placeholder} AND user_id = {placeholder}
    """, (found_id, user["user_id"]))

    item = cursor.fetchone()

    if not item:
        cursor.close()
        conn.close()
        return jsonify({"message": "Item not found or unauthorized!"}), 404

    image_path = item["image_path"]

    cursor.execute(f"""
        DELETE FROM found_items
        WHERE found_id = {placeholder} AND user_id = {placeholder}
    """, (found_id, user["user_id"]))

    conn.commit()
    cursor.close()
    conn.close()

    if image_path:
        image_file = os.path.join(UPLOAD_FOLDER, os.path.basename(image_path))
        if os.path.isfile(image_file):
            os.remove(image_file)

    return jsonify({"message": "Found item deleted successfully!"}), 200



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

    cursor.close()
    conn.close()

    return jsonify({
        "lost_items": lost_items,
        "found_items": found_items
    }), 200


# Display uploaded images
@app.route("/uploads/<filename>", methods=["GET"])
def display_image(filename):

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


# Get contact details of the person who found an item
@app.route("/found/<int:found_id>/contact", methods=["GET"])
def contact_finder(found_id):

    user = authenticate_request()

    if not user:
        return jsonify({
            "message": "Unauthorized access!"
        }), 401

    conn = get_connection()
    cursor = conn.cursor()

    placeholder = "%s" if DATABASE_URL else "?"

    cursor.execute(f"""
        SELECT users.username, users.email
        FROM found_items
        JOIN users ON found_items.user_id = users.user_id
        WHERE found_items.found_id = {placeholder}
    """, (found_id,))

    finder = cursor.fetchone()

    cursor.close()
    conn.close()

    if not finder:
        return jsonify({
            "message": "Found item or finder not found!"
        }), 404

    return jsonify({
        "username": finder["username"],
        "email": finder["email"]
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


# Run Flask server
if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
