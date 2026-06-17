import requests

class InventoryDashboardService:

    def __init__(self, session):
        self.session = session

    def lowest_stock(self):
        result = requests.get(
            f"{self.session.base_url}/inventory/lowest_stock",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return None

        return result.json()
    
    def notifications(self):
        pass

    def stock_pull(self):
        result = requests.get(
            f"{self.session.base_url}/inventory/stockpull/dashboard",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()

    def stock_count(self):
        pass