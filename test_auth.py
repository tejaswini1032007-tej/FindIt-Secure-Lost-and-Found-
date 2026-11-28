
import requests

SERVER = "http://127.0.0.1:5000"

# Register a user
register_data = {
    "username": "StudentA",
    "email": "studenta@gmail.com",
    "password": "student123"
}

response = requests.post(
    SERVER + "/register",
    json=register_data
)

print("Registration:", response.json())


# Login user
login_data = {
    "email": "studenta@gmail.com",
    "password": "student123"
}

response = requests.post(
    SERVER + "/login",
    json=login_data
)

print("Login:", response.json())
