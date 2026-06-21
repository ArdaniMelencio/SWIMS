from frontend.core.session import session

class InventoryManagementService:

    def stock_movement(self):
        result = session.get(
            f"{session.base_url}/inventory/stock_movement",
        )

        if result.status_code != 200:
            return None

        return result.json()
    
    def product_inventory(self):
        result = session.get(
            f"{session.base_url}/inventory/product_inventory",
        )

        if result.status_code != 200:
            return []

        return result.json()

    def _get_stock_in_report(self, endpoint):
        result = session.get(
            f"{session.base_url}{endpoint}",
        )

        if result.status_code != 200:
            return []

        return result.json()


    def get_weekly_stock_in(self):
        return self._get_stock_in_report(
            "/inventory/stockin/get_weekly"
        )


    def get_monthly_stock_in(self):
        return self._get_stock_in_report(
            "/inventory/stockin/get_monthly"
        )


    def _get_stock_pull_report(self, endpoint):
        result = session.get(
            f"{session.base_url}{endpoint}",
        )

        if result.status_code != 200:
            return []

        return result.json()
    
    def get_weekly_stock_pull(self):
        return self._get_stock_pull_report(
            "/inventory/stockpull/get_weekly"
        )

    def get_monthly_stock_pull(self):
        return self._get_stock_pull_report(
            "/inventory/stockpull/get_monthly"
        )

    def stock_out_report(self, period):
        result = session.get(
            f"{session.base_url}/inventory/stockout/read",
            params={"period": period},
        )

        if result.status_code != 200:
            return []

        return result.json()