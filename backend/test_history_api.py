
from app import create_app

app = create_app()
client = app.test_client()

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
    from flask_jwt_extended import decode_token
    with app.app_context():
         print("TEST USER ID:", decode_token(token)["sub"])

    response = client.get(
        "/api/history",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print("\nHISTORY API STATUS:", response.status_code)
    print("\nHISTORY API RESPONSE:")
    print(response.json)

else:
    print("Login failed:", login_response.json)
