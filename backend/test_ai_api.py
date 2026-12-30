
from app import create_app

app = create_app()
client = app.test_client()

# Login
login_response = client.post(
    "/api/auth/login",
    json={
        "email": "muskan.test2026@gmail.com",
        "password": "Muskan@12345"
    }
)

print("LOGIN STATUS:", login_response.status_code)

if login_response.status_code == 200:

    token = login_response.json["access_token"]

    sample_code = """
def divide(a, b):
    return a / b

print(divide(10, 0))
"""

    response = client.post(
        "/api/ai/review",
        json={"code": sample_code},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print("\nAI REVIEW API STATUS:", response.status_code)
    print("\nAI REVIEW API RESPONSE:")
    print(response.json)

else:
    print("Login failed:", login_response.json)
