import requests

class AdminService:

    def __init__(self, session):
        self.session = session

    def get_audit_logs(self):
        response = requests.get(
            f"{self.session.base_url}/inventory/audit",
            headers=self.session.get_headers()
        )
        response.raise_for_status()
        return response.json()
