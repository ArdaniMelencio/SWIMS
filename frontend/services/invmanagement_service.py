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

    def stock_in_report(self, period):
        result = requests.get(
            f"{self.session.base_url}/inventory/stockin/read",
            params={"period": period},
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()

    def stock_pull_report(self, period):
        result = requests.get(
            f"{self.session.base_url}/inventory/stockpull/read",
            params={"period": period},
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()

    def stock_out_report(self, period):
        result = requests.get(
            f"{self.session.base_url}/inventory/stockout/read",
            params={"period": period},
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()