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
        response.raise_for_status()
        return response.json()