import curses
from curses.textpad import Textbox
from getpass import getpass
from shared.schemas.employee_schema import UpdateEmployee


def employee_menu(self):
        
        def create_employee(dummy):

            
            scr = self.stdscr
            scr.clear()

            curses.curs_set(1)
            
            for i, values in enumerate(["Employee ID:", "Role ID:", "Name:", "Email:", "Number:", "Password:", "(8 Chars or Above)"]):
                scr.addstr(i, 0, values)
            
            windows = []
            text_boxes = []
            inputs = []
            
            for i in range(6):
                window = curses.newwin(1, 50, i, 20)
                window.keypad(True)
                windows.append(window)
        
            for i in windows:
                text_boxes.append(Textbox(i))

            scr.refresh()
            
            for i, box in enumerate(text_boxes):
                scr.move(i, 20)
                box.edit()
                inputs.append(box.gather())

            
            curses.curs_set(0)
            
            scr.addstr(8, 2, "Press any key to exit...")
    
            # Wait for user to press a key
            scr.getch()
            
            #employee_id=input("Employee ID: ")
            #role_id=int(input("Role ID: "))
            #name=input("Name: ")
            #password= getpass("Enter Password: ")
            #email=input("Email: ")
            #contact=input("Number: ")
            #
            result = self.session.post(
                url = self.url + "/system/employees/create",
                json= {
                    "id" : inputs[0],
                    "role_id" : int(inputs[1]),
                    "name" : inputs[2],
                    "email" : inputs[3],
                    "contact" : inputs[4],
                    "pwd_hash" : inputs[5]
                    }
                ).json()
            
            print(result)
        
        def read_employee(self):
            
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
        
        def update_employee(self):
            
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
        
        def delete_employee(self):
            
            result = self.session.post(
                url = self.url + "/system/employees/delete",
                json = {
                    "id": input("Enter Employee ID: ")
                }
            ).json()
        
            print(result)
            input()
        
        
        menu = [
            "Create",
            "View All",
            "Update Data",
            "Delete",
            "Exit"
            ]
        
        selection = [
            create_employee,
            read_employee,
            update_employee,
            delete_employee
        ]
        
        self.nav(menu_name="Employee", texts = menu, functions = selection)