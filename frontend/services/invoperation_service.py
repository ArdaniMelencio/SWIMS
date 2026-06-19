import requests

class InventoryOperationService:

    def __init__(self, session):
        self.session = session
    
    def get_inventory(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/stockpull/read",
            headers=self.session.get_headers()
        )
        if response.status_code != 200:
            return []
        return response.json()

    def get_stock_in(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/stockin/read",
            headers=self.session.get_headers()
        )
        if response.status_code != 200:
            return []
        return response.json()

    def stock_in(self, data):
        response = requests.post(
            f"{self.session.base_url}/inventory/stockin/create",
            json=data,
            headers=self.session.get_headers()
        )

        return response.json()
    
    def get_stock_outs(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/stockout/read",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def stock_out(self, payload):
        print(payload)
        result = requests.post(
            f"{self.session.base_url}/inventory/stockout/create",
            json=payload,
            headers=self.session.get_headers()
        )

        if result.status_code not in [200, 201]:
            return None

        return result.json()
    
    def get_stock_in(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/stockin/read",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_stock_pulls(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/stockpull/read",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()


    def stock_pull(self, payload):
        print(payload)

        result = requests.post(
            f"{self.session.base_url}/inventory/stockpull/create",
            json=payload,
            headers=self.session.get_headers()
        )

        if result.status_code not in [200, 201]:
            return None

        return result.json()