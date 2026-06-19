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
        result = requests.get(
            f"{self.session.base_url}/inventory/audit",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return None

        return result.json()[:2]

    def stock_pull(self):
        result = requests.get(
            f"{self.session.base_url}/inventory/stockpull/dashboard",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()

    def _stock_count(self, endpoint, result_key):
        result = requests.get(
            f"{self.session.base_url}/inventory/product_inventory",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        data_list = []

        for item in result.json():
            response = requests.post(
                f"{self.session.base_url}/inventory/{endpoint}",
                json={"inventory_id": item["inventory_id"]},
                headers=self.session.get_headers()
            )

            if response.status_code != 200:
                continue

            data_list.append({
                "name": item["product_name"],
                "values": response.json().get(result_key, 0)
            })

        return data_list

    def stock_count_daily(self):
        return self._stock_count(
            "get_daily",
            "stock_count_daily"
        )

    def stock_count_weekly(self):
        return self._stock_count(
            "get_weekly",
            "stock_count_weekly"
        )

    def stock_count_monthly(self):
        return self._stock_count(
            "get_monthly",
            "stock_count_monthly"
        )