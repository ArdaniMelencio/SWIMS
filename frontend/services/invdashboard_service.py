from typing import Dict, List, Optional

from frontend.core.session import session

class InventoryDashboardService:

    def lowest_stock(self) -> Optional[List[Dict]]:
        result = session.get(
            f"{session.base_url}/inventory/lowest_stock",
        )

        if result.status_code != 200:
            return None

        return result.json()
    
    def notifications(self):
        result = session.get(
            f"{session.base_url}/inventory/audit",
        )

        if result.status_code != 200:
            return None

        return result.json()

    def stock_pull(self):
        result = session.get(
            f"{session.base_url}/inventory/stockpull/dashboard",
        )

        if result.status_code != 200:
            return []

        return result.json()

    def _stock_count(self, endpoint, result_key):
        result = session.get(
            f"{session.base_url}/inventory/product_inventory",
        )

        if result.status_code != 200:
            return []

        data_list = []

        for item in result.json():
            response = session.post(
                f"{session.base_url}/inventory/{endpoint}",
                json={"inventory_id": item["inventory_id"]},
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