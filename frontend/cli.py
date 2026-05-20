import requests
import socket
import asyncio
from getpass import getpass

from shared.schemas import CreateEmployee, Login
from zeroconf.asyncio import AsyncZeroconf # type: ignore[misc]
current_login : str = ""

access_token : str = ""
refresh_token: str = ""

async def get_ip_from_service(instance_name: str) -> str | None:
    
    async with AsyncZeroconf() as zc:
        
        info = await zc.async_get_service_info("_http._tcp.local.", instance_name)
        if not info:
            return None
        
        return socket.inet_ntoa(info.addresses[0])
    

    
url = "http://" + str(asyncio.run(get_ip_from_service("swims._http._tcp.local.")) or "127.0.0.1") + ":8000"

def test_login():
    
    global current_login
    login = Login(
        id=input("Enter Employee ID: "),
        password=getpass("Enter Employee Password: ")
    )

    current_login = login.id
    result = requests.post(url=f"{url}/system/employees/auth/login", json=login.model_dump())
    
    global access_token, refresh_token
    
    access_token = result.json()["access_token"]
    refresh_token = result.json()["refresh_token"]
    
    return result

def create_employee():
    
    employee_id=input("Employee ID: ")
    role_id=int(input("Role ID: "))
    name=input("Name: ")
    password= getpass("Enter Password: ")
    email=input("Email: ")
    contact=input("Number: ")
    
    
    result = requests.post(
        url = f"{url}/system/employees/create",
        json= {
            "employee_id" : employee_id,
            "role_id" : role_id,
            "name" : name,
            "password" : password,
            "email" : email,
            "contact" : contact
        },
        headers={
            "Authorization": f"bearer {access_token}"
        }
    )
    
    
    print(result.json())

def delete_employee():
    
    id = input("Enter ID: ")
    print(current_login)
    
    result = requests.post(
        url = f"{url}/system/employees/delete",
        json={
            "id":id
        },
        headers={
            "Authorization": f"bearer {access_token}"
        }
    )
    
    print(result.json())

def view_employees():
    
    result = requests.get(
        url = f"{url}/system/employees/read",
        
        headers={
            "Authorization": f"bearer {access_token}"
        }
    )
    
    _ = [print(f"{employee["id"]}\n{employee["name"]}") for employee in result.json()]

if False:
    
    while True:
        print("MENU\n1. Create Employee\n2. Delete Employee\n3. View Employees\n4. Exit")

        selection = {
            "1":create_employee,
            "2":delete_employee,
            "3":view_employees
        }

        selected = input("Enter Selected: ")

        if selected in selection:
            selection[selected]()
        elif selected == "4":
            print(current_login, access_token)
            requests.post(
                url = f"{url}/system/employees/auth/logout",
                json = {
                    "id":current_login
                },
                headers={
                    "Authorization": f"bearer {access_token}"
                })
            break
        
        
class CLI:
    
    def __init__(self):
        
        asyncio.run(self.startup())
        self.session = requests.Session()
        
        if self.login():
            self.main()
        
    async def startup(self, port : int = 8000):
        async with AsyncZeroconf() as zero:
            service_info = await zero.async_get_service_info("_http._tcp.local.", "swims._http._tcp.local.")
            
        self.url = "http://" + str(socket.inet_ntoa(service_info.addresses[0]) or "127.0.0.1") + ":" + str(port)
        print(self.url)
    
    def login(self):
        
        login = Login(
            id = input("Enter Employee ID: "),
            password = getpass("Enter Employee Password: ")
        )
        
        result = self.session.post(
            url  = self.url + "/system/employees/auth/login",
            json = login.model_dump(),
            ).json()
        
        self.access_token = result["access_token"]
        self.refresh_token = result["refresh_token"]
        
        self.session.headers.update({"Authorization": f"bearer {self.access_token}"})
        
        return True
    
    def main(self):
        
        print("Suckmahdih")
        pass
        
cli = CLI()