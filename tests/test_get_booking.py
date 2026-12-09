import requests

BASE_URL = "https://restful-booker.herokuapp.com"

def test_get_booking_by_valid_id(created_booking):
    booking_id = created_booking['bookingid']
    response = requests.get(f"{BASE_URL}/booking/{booking_id}")

    assert response.status_code == 200
    assert created_booking['data'] == response.json()
