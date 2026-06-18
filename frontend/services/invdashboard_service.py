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

        return result.json()

    def stock_pull(self):
        result = requests.get(
            f"{self.session.base_url}/inventory/stockpull/dashboard",
            headers=self.session.get_headers()
        )

        if result.status_code != 200:
            return []

        return result.json()

    def stock_count(self):
        
        result = requests.get(
            url=f"{self.session.base_url}/inventory/product_inventory",
            headers=self.session.get_headers()
        ).json()

        data_list = []

        for item in result:
            stockin = requests.post(
                    url=f"{self.session.base_url}/inventory/get_daily",
                    json={"inventory_id":item["inventory_id"]},
                    headers=self.session.get_headers()
                )
            
            data_list.append({
                "name":item["product_name"],
                "values":stockin.json()['stock_count_daily']
            })
            
        
        return data_list# TODO: TEMPORARY 