import requests

class InventoryDashboardService:

    def __init__(self, session):
        self.session = session

    def lowest_stock(self):
        result = requests.get(
            f"{self.session.base_url}/system/inventory/read",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return None

        data = result.json()

        if not data:
            return None

        return min(data, key=lambda x: x["system_count"])
    
    def notifications(self):
        pass

    def stock_pull(self):
        pass

    def stock_count(self):
        pass