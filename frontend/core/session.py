import asyncio
from dataclasses import dataclass

import requests
from zeroconf.asyncio import AsyncZeroconf


class Session(requests.Session):
    
    def __init__(self) -> None:
        
        self.base_url : str = asyncio.run(self.discover_swims_server()) or ""

        self.access_token: str | None = None
        self.refresh_token: str | None = None
        self.employee_id: str | None = None
        self.role: str | None = None

        self.emp_url = "/system/employees"
        super().__init__()

    async def discover_swims_server(self):
        async with AsyncZeroconf() as zeroconf:

            service = await zeroconf.async_get_service_info(
                "_http._tcp.local.",
                "swims._http._tcp.local."
            )

            if service is None:
                return None

            ip = service.parsed_addresses()[0]

            if ip == "0.0.0.0":
                ip = "127.0.0.1"

            port = service.port

            return f"http://{ip}:{port}"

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
            self.base_url = asyncio.run(self.discover_swims_server()) or ""

        if not self.base_url:
            raise Exception("SWIMS server not found")

        result = self.post(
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
            
            self.headers.update({"Authorization":f"Bearer {self.access_token}"})
        return result
    
    def logout(self):


        result = self.get(
            url=f"{self.base_url}/system/employees/auth/logout",
        )

        if result.ok:
            self.access_token = None
            self.refresh_token = None
            self.employee_id = None

        return result

    def clear(self):
        self.access_token = None
        self.refresh_token = None
        self.employee_id = None
        self.role = None

    def refresh_auth(self):
                
        try:
            result = self.post(
                url = str(self.base_url) + "/system/employees/auth/refresh",
                json = {
                    "refresh_token": self.refresh_token
                }
            )

            self.headers.update({
                "Authorization":f"bearer {result.json()}",
                'Content-Type': 'application/json',
                'accept': 'application/json',})
            return True
        except:
            return False

session : Session

def start_session():
    global session
    session = Session()
    return session