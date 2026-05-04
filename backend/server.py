# Backend Modules
from backend.db.engine import launch_engine

# Shared Modules
from shared.log_handler import log 
from shared.authentication import requires
import shared.log_handler

# File path
from pathlib import Path
import os, time

# Auth and Encryption
from cryptography.fernet import Fernet
import bcrypt
import getpass
import json

SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
    
@log
def first_start():    

    # Create directory
    if not os.path.exists(SWIMS_URL):
        os.makedirs(SWIMS_URL)
        
    # Create login auth
    if not os.path.exists(CONFIG_URL):
        print("SWIMS -- One-Time Authentication Prompt")
        
        username = input("Enter server name: ")
        database_auth = f"{username}-{time.time()}"
        
        # Fernet background for db auth
        key     = Fernet.generate_key() # Save in JSON too
        fernet  = Fernet(key)
        encrypted_pass = fernet.encrypt(database_auth.encode("utf-8"))
        
        # --- Password ---
        password = getpass.getpass("Enter server password: ")
        if password == "":
            raise ValueError("Password cannot be empty... Exiting")
        retry_pwd = getpass.getpass("Confirm password: ")
        
        if password != retry_pwd:
            raise ValueError("Incorrect Password!")
            
        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        # ----------------
        
        jsonify = {
            'username'  : username,
            'db_key'    : key.decode("utf-8"),
            'db_pw'     : encrypted_pass.decode("utf-8"),
            'server_pw' : hashed.decode("utf-8") 
        }
        
        # Insert data into config
        with open(CONFIG_URL, 'x') as config_file:
            config_file.write(json.dumps(jsonify, indent=4))
            
        return True
        
def require_login():
    
    print("SWIMS -- Server Activation Auth")
    input_name = input("Enter name: ")
    input_pass = getpass.getpass("Enter password: ")
    
    with open(CONFIG_URL, 'r') as file:
        data = json.loads(file.read())
        
        if data['username'] == input_name and bcrypt.checkpw(input_pass.encode('utf-8'), data['server_pw'].encode('utf-8')):
            print(f"Logged in as {input_name}")
        else:
            print("Wrong login")
            exit()

if __name__ == "__main__":
    
    if not first_start():
        require_login()
    
    launch_engine(CONFIG_URL)