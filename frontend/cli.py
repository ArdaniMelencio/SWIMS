import requests
import socket
import asyncio
import os
from getpass import getpass

from shared.schemas import Login
from shared.schemas.employee_schema import UpdateEmployee
from shared.schemas.warehouse_schema import CreateWarehouse
from zeroconf.asyncio import AsyncZeroconf # type: ignore[misc]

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
            pwd_hash = getpass("Enter Employee Password: ")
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
        
        while True:
            self.clear()
            
            print("====SWIMS CLIENT====")
            print("----    Menu    ----")
            print("1. Employee Menu")
            print("2. Warehouse Menu")
            print("4. Exit")
            print("5. Refresh Token")
            selection = {
                "1" : self.employee_menu,
                "2" : self.warehouse_menu,
                "5" : self.refresh_token_function
            }
            
            selected = input("\nEnter selected: ")
            if selected in selection.keys():
                selection[selected]()
                
            elif selected == "4":
                result = self.session.get(
                    url = self.url + "/system/employees/auth/logout"
                ).json()
                
                print(result)
                break
        
    def refresh_token_function(self):
        
        result = self.session.post(
            url = self.url + "/system/employees/auth/refresh",
            json = {
                "refresh_token" : self.refresh_token 
            }
        ).json()
        
        self.session.headers.update({"Authorization": f"bearer {result}"})

        input(result)
    
    def employee_menu(self):
        
        def create_employee():
            
            employee_id=input("Employee ID: ")
            role_id=int(input("Role ID: "))
            name=input("Name: ")
            password= getpass("Enter Password: ")
            email=input("Email: ")
            contact=input("Number: ")
            
            result = self.session.post(
                url = self.url + "/system/employees/create",
                json= {
                    "id" : employee_id,
                    "role_id" : role_id,
                    "name" : name,
                    "pwd_hash" : password,
                    "email" : email,
                    "contact" : contact
                    }
                ).json()
            
            print(result)
        
        def read_employee():
            
            result = self.session.get(
                url = self.url + "/system/employees/read",
            )
            if result.status_code == 500:
                print(result.json())
                input()
                return
            
            result = result.json()
            print()
            _ = [print(f"{employee["id"]}: {employee["name"]} -- {employee["last_login"]}") for employee in result]
            input()
        
        def update_employee():
            
            request = UpdateEmployee(
                id = input("Enter ID: "),
                name = input("Name: "),
                contact = input("Contact"),
                email= input("Email: ")
            )
            print(request.model_dump_json())
            result = self.session.post(
                url = self.url + "/system/employees/update",
                json = request.model_dump()
            ).json()
            
            print(result)
            input()
        
        def delete_employee():
            
            result = self.session.post(
                url = self.url + "/system/employees/delete",
                json = {
                    "id": input("Enter Employee ID: ")
                }
            ).json()
        
            print(result)
            input()
        
        
        while True:
            
            self.clear()
            print("====SWIMS CLIENT====")
            print("----  Employee  ----")
            print("1. Create new employee")
            print("2. View all employees")
            print("3. Update employee data")
            print("4. Delete employee")
            print("5. Exit")
            selection = {
                "1" : create_employee,
                "2" : read_employee,
                "3" : update_employee,
                "4" : delete_employee
            }
            
            selected = input("\nEnter selected: ")
            if selected in selection.keys():
                selection[selected]()
                
            elif selected == "5":
                break
    
    def warehouse_menu(self):
        
        def create_warehouse():
            
            request = CreateWarehouse(
                address=input("Enter Address: "),
                contact=input("Enter Contact: ")
            )
            print(request.model_dump())
            input()
            result = self.session.post(
                url = self.url + "/system/warehouse/create",
                json = request.model_dump()
            ).json()
            
            input(result)
        
        def read_warehouse():
            
            result = self.session.get(
                url = self.url + "/system/warehouse/read"
            ).json()
            
            input(result)
        
        def update_warehouse():
            
            id      = int(input("Enter id: "))
            address = input("Enter new address: ") 
            contact = input("Enter new contact: ")
            result = self.session.post(
                url = self.url + "/system/warehouse/update",
                json = {
                    "id"      : id,
                    "address" : address if address != "" else None,
                    "contact" : contact if contact != "" else None
                }
            ).json()
            
            input(result)
        
        def delete_warehouse():
            
            id  = int(input("Enter id: "))
            
            result = self.session.post(
                url = self.url + "/system/warehouse/delete",
                json = {
                    "id" : id
                }
            ).json()
            
            input(result)

        while True:
            
            self.clear()
            print("====SWIMS CLIENT====")
            print("----  Warehouse ----")
            print("1. Create new warehouse")
            print("2. View all warehouses")
            print("3. Update warehouse data")
            print("4. Delete warehouse")
            print("5. Exit")
            selection = {
                "1" : create_warehouse,
                "2" : read_warehouse,
                "3" : update_warehouse,
                "4" : delete_warehouse
            }
            
            selected = input("\nEnter selected: ")
            if selected in selection.keys():
                selection[selected]()
                
            elif selected == "5":
                break
        
    
    def clear(self):
        if 'nt' in os.name:
            os.system("cls")
        else:
            os.system("clear")
        
cli = CLI()