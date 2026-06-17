import requests

class InventoryDashboardService:

    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url

    def remaining_stock(self):
        result = requests.get(
            f"{self.base_url}/system/inventory/read",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()