import curses
from requests import Session

from frontend.cli.menu.base_menu import BaseMenu
from frontend.cli.menu.employee_menu import EmployeeMenu
from frontend.cli.menu.role_menu import RoleMenu
from frontend.cli.menu.warehouse_menu import WarehouseMenu

class Menu(BaseMenu):
    
    def __init__(self, stdscr, session : Session, url : str):
        
        super().__init__(stdscr, session, url)
        
        self.main()
        
    def main(self):
        
        self.stdscr.clear()
        self.stdscr.refresh()
        
        self.nav = {
                "Employees": EmployeeMenu,
                "Roles":RoleMenu,
                "Products":EmployeeMenu,
                "Warehouses":WarehouseMenu,
                "Exit":None
            }
        
        self.menu_nav("Main Menu", self.nav)
        
        return
        
    