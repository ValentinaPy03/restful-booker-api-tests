import requests

class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def create_token(self, username, password):
        payload = {
            "username" : username,
            "password" : password
        }
        return requests.post(f"{self.base_url}/auth", json=payload)

    def get_booking_ids(self, params=None):
        return requests.get(f"{self.base_url}/booking", params=params)

    def get_booking(self, booking_id):
        return requests.get(f"{self.base_url}/booking/{booking_id}")

    def create_booking(self, data):
        return requests.post(f"{self.base_url}/booking", json=data)

    def _auth_headers(self, token):
        if token:
            return {"Cookie": f"token={token}"}
        else:
            return {}

    def update_booking(self, booking_id, data, token=None):
        headers = self._auth_headers(token)
        return requests.put(f"{self.base_url}/booking/{booking_id}", json=data, headers=headers)

    def partial_update_booking(self, booking_id, data, token=None):
        headers = self._auth_headers(token)
        return requests.patch(f"{self.base_url}/booking/{booking_id}", json=data, headers=headers)

    def delete_booking(self, booking_id, token=None):
        headers = self._auth_headers(token)
        return requests.delete(f"{self.base_url}/booking/{booking_id}", headers=headers)