import asyncio
import curses
import socket

from curses.textpad import Textbox, rectangle
from typing import Any, Optional, Text, Union

import requests
from requests import Session
from frontend.cli.menu.main_menu import Menu
from shared.schemas.employee_schema import Login
from zeroconf.asyncio import AsyncZeroconf # type: ignore[misc]
 
class CustomSession(Session):
    
    def set_refresh_token(self, refresh_token : str):
        
        self.refresh_token = refresh_token
        
    def set_base_url(self, url : str):
        
        self.base_url = url
    
    def authenticate(self):
        
        try:
            result = self.post(
                url = self.base_url + "/system/employees/auth/refresh",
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

    def request(self, method, url, **kwargs): # type: ignore[misc]
        
        result = super().request(method, url, **kwargs)
        attempts = 5
        
        while (result.status_code == 401 and attempts > 0):
            if self.authenticate():
                result = super().request(method, url, **kwargs)
                break
            else:
                attempts -= 1
        
        return result
        

class CLI:
    
    def __init__(self):
        
        try:
            
            asyncio.run(self.zeroconf_startup())
            self.session = CustomSession()
            self.session.set_base_url(self.base_url)
            
            curses.wrapper(self.run_application)

        except KeyboardInterrupt:
            print("Ctrl+C executed: Exiting...")
        except Exception as e:
            print(f"Failed running application: {e}")
        
        self.logout()

    async def zeroconf_startup(self, port : int = 6700):
        async with AsyncZeroconf() as zeroconf:
            service_information = await zeroconf.async_get_service_info("_http._tcp.local.", "swims._http._tcp.local.")
            ip_address = str(socket.inet_ntoa(service_information.addresses[0]) or "127.0.0.1")
        if ip_address == "0.0.0.0":
            ip_address = "127.0.0.1"
        self.base_url = "http://" + ip_address + ":" + str((service_information.port) or port)
    
    def run_application(self, stdscr):
        
        if self.login(stdscr):
            self.main_menu = Menu(stdscr, self.session, self.base_url)
    
    def logout(self):
        
        if self.__dict__.get("access_token") != "":
            self.session.get(
                        url = self.base_url + "/system/employees/auth/logout"
                    )
        
    def login(self, stdscr):
        
        curses.curs_set(0)
        stdscr.clear()
        stdscr.keypad(True)
        
        ascii_art = """\
                ▄█████▀▀      
            ▄▄██████▄         ████████  ██      ██ ██ ██      ██  ████████
           █                 ██      ██ ██      ██ ██ ███    ███ ██      ██
            ▀▀▀▀▀▀▀▀█▄       ██         ██  ██  ██ ██ ████  ████ ██        
            ▄▄       █        ████████  ██ ████ ██ ██ ██ ████ ██  ████████
        ▄ ▄██▀ ██████▀               ██ ████  ████ ██ ██  ██  ██         ██
      ▄██ ▀▀▀ ██████         ██      ██ ███    ███ ██ ██      ██ ██      ██
    ▄█████████▀▀▀▀▀           ████████  ██      ██ ██ ██      ██  ████████
   ██████████ ▄█████▀        ______________________________________________
    ▀▀▀▀▀▀▀▀  ▀▀▀▀           SCALABLE WAREHOUSE INVENTORY MANAGEMENT SYSTEM\
"""
        stdscr.addstr(0, 0, str(ascii_art))
    
        login_window = curses.newwin(5, 75, 11, 1)
        login_window.keypad(True)
        stdscr.refresh()
        login_window.border()
        login_window.addstr(1, 4, "USERNAME: ")
        login_window.addstr(2, 4, "PASSWORD: ")
        login_window.addstr(3, 4, "Zeroconf IP: " + self.base_url)
        
        boxes = [
            Textbox(curses.newwin(1, 50, i, 15)) for i in [12,13]
        ]
        inputs = []
        login_window.refresh()

        for i in [1,2]:
            login_window.move(i, 15)
            boxes[i-1].edit()
            inputs.append(boxes[i-1].gather())
        
        login = Login(
            id = inputs[0].rstrip(),
            pwd_hash = inputs[1].rstrip()
        )
        
        result = self.session.post(
            url  = self.base_url + "/system/employees/auth/login",
            json = login.model_dump(),
            timeout=30
            ).json()
        
        self.access_token = result["access_token"]
        self.refresh_token = result["refresh_token"]
        
        self.session.headers.update({"Authorization": f"bearer {self.access_token}"})
        self.session.set_refresh_token(self.refresh_token)

        return True

cli = CLI()