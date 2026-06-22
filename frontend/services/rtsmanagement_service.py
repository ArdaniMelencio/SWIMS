from frontend.core.session import session

class RTSManagementService:

    def add_record(self, waybill: str, platform: str, sku: str, qty: int, customer_name: str = "N/A", customer_contact: str = "N/A", reason: str = ""):
        payload = {
            "customer": {
                "name": customer_name,
                "contact": customer_contact
            },
            "order": {
                "waybill": waybill,
                "courier": "N/A",
                "platform": platform
            },
            "rts": {
                "reason": reason if reason else f"SKU: {sku} | Qty: {qty}"
            }
        }
        response = session.post(
            f"{session.base_url}/rts/record",
            json=payload,
        )

        if response.status_code not in [200, 201]:
            return None

        return response.json()

    def get_rts_status(self):
        response = session.get(
            f"{session.base_url}/rts/view_status",
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_rts_records(self):
        response = session.get(
            f"{session.base_url}/rts/view_records",
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_rts_products(self):
        response = session.get(
            f"{session.base_url}/system/product/read",
        )