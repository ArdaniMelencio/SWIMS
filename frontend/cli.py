import requests
from getpass import getpass

from shared.schemas import CreateEmployee, Login

current_login : str = ""

access_token : str = ""
refresh_token: str = ""

def test_login():
    
    global current_login
    login = Login(
        id=input("Enter Employee ID: "),
        password=getpass("Enter Employee Password: ")
    )

    current_login = login.id
    result = requests.post(url="http://127.0.0.1:8000/employees/auth/login", json=login.model_dump())
    print(result.json())
    
    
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
        url = "http://127.0.0.1:8000/employees/create",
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
        url = "http://127.0.0.1:8000/employees/delete",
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
        url = "http://127.0.0.1:8000/employees/employees",
        
        headers={
            "Authorization": f"bearer {access_token}"
        }
    )
    
    _ = [print(f"{employee["id"]}\n{employee["name"]}") for employee in result.json()]

if test_login():
    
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
                url = "http://127.0.0.1:8000/employees/auth/logout",
                json = {
                    "id":current_login
                },
                headers={
                    "Authorization": f"bearer {access_token}"
                })
            break