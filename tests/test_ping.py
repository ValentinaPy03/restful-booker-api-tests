import requests

BASE_URL = "https://restful-booker.herokuapp.com"

def test_ping_service_is_available():
    response = requests.get(f"{BASE_URL}/ping")

    assert response.status_code == 201