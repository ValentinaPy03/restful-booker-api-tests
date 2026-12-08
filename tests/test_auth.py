import requests

BASE_URL = "https://restful-booker.herokuapp.com"
payload_auth = {
    "username" : "admin",
    "password" : "password123"
}

payload_auth_wrong_password = {
    "username" : "admin",
    "password" : "123password"
}

payload_auth_wrong_login = {
    "username" : "admin_admin",
    "password" : "password123"
}


def test_successful_create_token():
    response = requests.post(f"{BASE_URL}/auth", json=payload_auth)

    assert response.status_code == 200
    assert 'token' in response.json()
    assert len(response.json()['token']) > 0

def test_wrong_password():
    response = requests.post(f"{BASE_URL}/auth", json=payload_auth_wrong_password)

    assert response.status_code == 401

def test_wrong_login():
    response = requests.post(f"{BASE_URL}/auth", json=payload_auth_wrong_login)

    assert response.status_code == 401