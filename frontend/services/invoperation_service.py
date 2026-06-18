import requests

class InventoryOperationService:

    def __init__(self, session):
        self.session = session
    
    def get_inventory(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/read",
            headers=self.session.get_headers()
        )

        return response.json()

    def stock_in(self, data):
        response = requests.post(
            f"{self.session.base_url}/inventory/stockin/create",
            json=data,
            headers=self.session.get_headers()
        )

        return response.json()