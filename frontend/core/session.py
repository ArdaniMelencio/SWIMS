import asyncio
from dataclasses import dataclass

import requests

from frontend.services.zeroconf_service import discover_swims_server

class Session(requests.Session):
    
    def __init__(self) -> None:
        
        self.base_url = asyncio.run(discover_swims_server())

        self.access_token: str | None = None
        self.refresh_token: str | None = None
        self.employee_id: str | None = None
        self.role: str | None = None

        self.emp_url = "/system/employees"
        super().__init__()

    @property
    def is_authenticated(self) -> bool:
        return self.access_token is not None

    def get_headers(self) -> dict:
        if not self.access_token:
            return {}

        return {
            "Authorization": f"Bearer {self.access_token}"
        }

    def login(self, empid, password):

        if not self.base_url:
            raise Exception("SWIMS server not found")

        result = requests.post(
            url=f"{self.base_url}/system/employees/auth/login",
            json={
                "id": empid,
                "pwd_hash": password
            }
        )

        if result.ok:
            data = result.json()

            self.access_token = data.get("access_token")
            self.refresh_token = data.get("refresh_token")
            self.employee_id = empid
            self.role = data.get("role")
            
            self.headers["Authorization"] = f"Bearer {self.access_token}"
        return result

    def clear(self):
        self.access_token = None
        self.refresh_token = None
        self.employee_id = None
        self.role = None

session : requests.Session | None = None

def start_session():
    global session
    session = Session()
    return session