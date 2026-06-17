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

        return result