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
def add_numbers(a, b):
    return a + b

print(add_numbers(10, 20))
"""

    response = client.post(
        "/api/analyze",
        json={"code": sample_code},
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print("\nANALYSIS API STATUS:", response.status_code)
    print("\nANALYSIS API RESPONSE:")
    print(response.json)

else:
    print("Login failed:", login_response.json)