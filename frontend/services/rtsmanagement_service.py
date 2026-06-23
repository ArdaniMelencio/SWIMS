from frontend.core.session import session

class RTSManagementService:

    def add_record(self,payload):

        response = session.post(
            f"{session.base_url}/rts/record",
            json=payload,
        )

        if response.status_code not in [200, 201]:
            return None

        return response.json()

    def update_rts_status(self, payload : dict):
        
        response = session.post(
            f"{session.base_url}/rts/status",
            json=payload
        )
        
        response.raise_for_status()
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
        
    