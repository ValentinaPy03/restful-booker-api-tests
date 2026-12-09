import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"

payload_auth = {
    "username" : "admin",
    "password" : "password123"
}


@pytest.fixture(scope='session')
def auth_token():
    response = requests.post(f"{BASE_URL}/auth", json=payload_auth)
    return response.json()['token']

@pytest.fixture(scope='function')
def created_booking(auth_token):
    booking_data = {
        "firstname" : "Jim",
        "lastname" : "Brown",
        "totalprice" : 111,
        "depositpaid" : True,
        "bookingdates" : {
            "checkin" : "2018-01-01",
            "checkout" : "2019-01-01"
        },
        "additionalneeds" : "Breakfast"
    }

    response = requests.post(f"{BASE_URL}/booking", json=booking_data)
    booking_id = response.json()['bookingid']
    yield {"bookingid": booking_id, "data": booking_data}
    requests.delete(f"{BASE_URL}/booking/{booking_id}", 
                    headers={'Cookie' : f"token={auth_token}"})