import requests
import socket
import asyncio
import os
from getpass import getpass

from shared.schemas import Login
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
        
        while True:
            self.clear()
            
            print("====SWIMS CLIENT====")
            print("----    Menu    ----")
            print("1. Employee Menu")
            print("4. Exit")
            selection = {
                "1" : self.employee_menu,
                "2" : self.warehouse_menu
            }
            
            selected = input("\nEnter selected: ")
            if selected in selection.keys():
                selection[selected]()
                
            elif selected == "4":
                break
        
    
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
                    "employee_id" : employee_id,
                    "role_id" : role_id,
                    "name" : name,
                    "password" : password,
                    "email" : email,
                    "contact" : contact
                    }
                ).json()
            
            print(result)
        
        def read_employee():
            
            result = self.session.get(
                url = self.url + "/system/employees/read",
                ).json()
            
            print()
            _ = [print(f"{employee["id"]}: {employee["name"]} -- {employee["last_login"]}") for employee in result]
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
                "4" : delete_employee
            }
            
            selected = input("\nEnter selected: ")
            if selected in selection.keys():
                selection[selected]()
                
            elif selected == "5":
                break
    
    def warehouse_menu(self):
        
        def create_warehouse():
            
            
            pass
        
        def read_warehouse():
            
            result = self.session.get(
                url = self.url + "/system/warehouse/read"
            ).json()
            
            print(result)
            input()
        
        
        while True:
            
            self.clear()
            print("====SWIMS CLIENT====")
            print("----  Warehouse ----")
            print("1. Create new warehouse")
            print("2. View all warehouses")
            print("3. Update employee data")
            print("4. Delete employee")
            print("5. Exit")
            selection = {
                "1" : create_warehouse,
                "2" : read_warehouse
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