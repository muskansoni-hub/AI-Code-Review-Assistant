from app import create_app
import uuid

app = create_app()
client = app.test_client()

# Register API Test
email = f"test_{uuid.uuid4().hex[:6]}@gmail.com"

register_response = client.post(
    "/api/auth/register",
    json={
        "name": "Test User",
        "email": email,
        "password": "Test@12345"
    }
)

print("REGISTER STATUS:", register_response.status_code)
print("REGISTER RESPONSE:", register_response.json)


# Login API Test
login_response = client.post(
    "/api/auth/login",
    json={
        "email": email,
        "password": "Test@12345"
    }
)

print("\nLOGIN STATUS:", login_response.status_code)
print("LOGIN RESPONSE:", login_response.json)