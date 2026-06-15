
import curses
from curses.textpad import rectangle
from inspect import isclass
from requests import Session

class BaseMenu:
    
    def __init__(self, stdscr, session : Session, url : str):
        
        self.session = session
        self.url = url
        self.stdscr = stdscr
        
        self.nav = {}
        
    def draw_menu_rect(self, height : int):
        rectangle(self.stdscr, 0, 0, height+1, 40)
        
    def menu_nav(self, title : str, entries : dict):
        
        self.entries = entries
        stdscr = self.stdscr
        
        curses.curs_set(0)
        
        current_nav = 0
        current_item = ""
        
        while True:
            
            if title == "Main Menu":
                stdscr.clear()
                stdscr.refresh()
        
            self.draw_menu_rect(len(entries.keys()))
            stdscr.addstr(0, 2, title)
            stdscr.refresh()
            
            for i, key in enumerate(entries.keys()):
                if current_nav == i:
                    stdscr.addstr(i+1, 1, f"{key:<20}", curses.A_REVERSE)
                    current_item = key
                else:
                    stdscr.addstr(i+1, 1, f"{key:<20}")

            key = stdscr.getch()
            
            if key == curses.KEY_UP:
                current_nav -= 1
            elif key == curses.KEY_DOWN:
                current_nav += 1
            elif key == curses.KEY_ENTER or key in [10, 33]:
                if not (self.pressed_enter(current_item)):
                    return
            
            
            if current_nav < 0:
                current_nav = len(entries.keys())-1
            elif current_nav > len(entries.keys())-1:
                current_nav = 0    
            
    def pressed_enter(self, item_key : str):
        
        if item_key in self.nav:
            if callable(self.nav[item_key]) and isclass(self.nav[item_key]):
                self.nav[item_key](self.stdscr, self.session, self.url)    
            elif callable(self.nav[item_key]):
                try:
                    self.nav[item_key]()
                except Exception as e:
                    return False
        if item_key == "Exit":
            return False
        
        return True