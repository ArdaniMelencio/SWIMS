import asyncio
import requests

from frontend.core.session import session
from frontend.services.zeroconf_service import discover_swims_server

class AuthService:

    def login(self, empid, password):

        base_url = asyncio.run(discover_swims_server())

        if not base_url:
            raise Exception("SWIMS server not found")

        session.base_url = base_url

        result = requests.post(
            url=f"{base_url}/system/employees/auth/login",
            json={
                "id": empid,
                "pwd_hash": password
            }
        )

        if result.ok:
            data = result.json()

            session.access_token = data.get("access_token")
            session.refresh_token = data.get("refresh_token")
            session.employee_id = empid
            session.role = data.get("role")

        return result
    
    def logout(self):
        result = requests.get(
            url=f"{session.base_url}/system/employees/auth/logout",
            headers=session.get_headers()
        )

        if result.ok:
            session.access_token = None
            session.refresh_token = None
            session.employee_id = None

        return result