import requests

class RTSManagementService:

    def __init__(self, session):
        self.session = session

    def add_record(self, waybill: str, platform: str, sku: str, qty: int):
        payload = {
            "customer": {
                "name": "N/A",
                "contact": "N/A"
            },
            "order": {
                "waybill": waybill,
                "courier": "N/A",
                "platform": platform
            },
            "rts": {
                "reason": f"SKU: {sku} | Qty: {qty}"
            }
        }
        response = requests.post(
            f"{self.session.base_url}/rts/record",
            json=payload,
            headers=self.session.get_headers()
        )

        if response.status_code not in [200, 201]:
            return None

        return response.json()

    def get_rts_status(self):
        response = requests.get(
            f"{self.session.base_url}/rts/view_status",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_rts_records(self):
        response = requests.get(
            f"{self.session.base_url}/rts/view_records",
            headers=self.session.get_headers()
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_rts_products(self):
        response = requests.get(
            f"{self.session.base_url}/system/product/read",
            headers=self.session.get_headers()
        )