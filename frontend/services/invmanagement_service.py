import requests

class InventoryManagementService:

    def __init__(self, session):
        self.session = session

    def stock_movement(self):
        result = requests.get(
            f"{self.session.base_url}/inventory/stock_movement",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return None

        return result.json()
    
    def product_inventory(self):
        result = requests.get(
            f"{self.session.base_url}/inventory/product_inventory",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()
