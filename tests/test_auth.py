import requests
import pytest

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
    body = response.json

    assert response.status_code == 200
    assert 'token' in body()
    assert len(body()['token']) > 0

@pytest.mark.xfail(reason="Bug #1: POST /auth returns 200 for invalid credentials", strict=True)
def test_wrong_password():
    response = requests.post(f"{BASE_URL}/auth", json=payload_auth_wrong_password)

    assert response.status_code == 401

@pytest.mark.xfail(reason="Bug #1: POST /auth returns 200 for invalid credentials", strict=True)
def test_wrong_login():
    response = requests.post(f"{BASE_URL}/auth", json=payload_auth_wrong_login)

    assert response.status_code == 401