import requests

class InventoryDashboardService:

    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url

    def remaining_stock(self):
        result = requests.get(
            f"{self.base_url}/system/product/remaining-stock",
            headers=self.session.get_headers()
        )

        return result.json()