import curses
from curses.textpad import rectangle, Textbox
from requests import Session

from frontend.cli.menu.base_menu import BaseMenu

class RoleMenu(BaseMenu):
    
    def __init__(self, stdscr, session : Session, url : str):
        
        super().__init__(stdscr, session, url)
        
        self.main()
    
    def action_rectangle(self, title : str, height : int, length : int):
        rectangle(self.stdscr, height, 0, height+length, 91)
        self.stdscr.addstr(height, 2, title)
    
    def create(self):
        
        items = ["Employee ID:", "Role ID:", "Name:", "Email:", "Number:", "Password:", "(8 Chars or Above)"]
        height = max(self.height, 5) + 2
        self.action_rectangle("Create", height, len(items))
        
        curses.curs_set(1)
            
        for i, values in enumerate(items):
            self.stdscr.addstr(height+1+i, 1, values)
            
        windows = []
        text_boxes = []
        inputs = []
            
        for i in range(6):
            window = curses.newwin(1, 50, height+1+i, 20)
            window.keypad(True)
            windows.append(window)
        
        for i in windows:
            text_boxes.append(Textbox(i))

        self.stdscr.refresh()
            
        for i, box in enumerate(text_boxes):
            self.stdscr.move(height+1+i, 20)
            box.edit()
            inputs.append(box.gather())

            
        curses.curs_set(0)
        
        result = self.session.post(
            url = self.url + "/system/role/create",
            json= {
                "id" : inputs[0],
                "role_id" : int(inputs[1]),
                "name" : inputs[2],
                "email" : inputs[3],
                "contact" : inputs[4],
                "pwd_hash" : inputs[5]
                }
            ).json()
        
        self.display()
    
    def delete(self):
        
        height = max(self.height, 5) + 2
        self.action_rectangle("Delete", height, 2)
        self.stdscr.addstr(height+1, 1, "Employee ID: ")
        
        self.stdscr.refresh()
        
        window = curses.newwin(1, 50, height+1, 20)
        textbox = Textbox(window)
        self.stdscr.move(height, 20)
        textbox.edit()
        id = textbox.gather()
        
        self.session.post(
                url = self.url + "/system/employees/delete",
                json = {
                    "id": id
                }
            )
        
        self.display()
        
    
    def display(self):
        
        self.stdscr.clear()
        
        result = self.session.get(
            url = self.url + "/system/role/read",
        )
        

        if result.status_code == 500:
            self.stdscr.addstr()
        else:
            result = result.json()
            self.height = len(result)
            
            rectangle(self.stdscr, 0, 41, max(len(result),4)+1, 41+50)
            self.stdscr.addstr(0, 44, "Role Table")
            _ = [self.stdscr.addstr(1+i, 42, f"{role["id"]}  {role["name"]}") for i, role in enumerate(result)]

            self.stdscr.refresh()
        
    def main(self):

        self.stdscr.clear()
        self.stdscr.refresh()

        self.nav = {
                "Create": self.create,
                "Update":"",
                "Delete": self.delete,
                "Exit":""
            }

        self.display()

        self.menu_nav("Role Menu", self.nav)
        
        return
    
    def draw_menu_rect(self, height: int):
        return super().draw_menu_rect(max(self.height, height))
