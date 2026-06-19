import requests

class RTSManagementService:

    def __init__(self, session):
        self.session = session

    def create_rts(self, payload):
        response = requests.post(
            f"{self.session.base_url}/rts/record",
            json=payload,
            headers=self.session.get_headers()
        )

        if response.status_code not in [200, 201]:
            return None

        return response.json()

    def get_rts_status(self):
        response = requests.get(
            f"{self.session.base_url}/rts/view_status",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_rts_records(self):
        response = requests.get(
            f"{self.session.base_url}/rts/view_records",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_rts_products(self):
        response = requests.get(
            f"{self.session.base_url}/system/product/read",
            headers=self.session.get_headers()
        )