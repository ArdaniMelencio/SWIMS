from shared import authentication
from shared.log_handler import log, set_level
from getpass import getpass
from pathlib import Path
import os
import bcrypt
import base64
import json
import argparse
import textwrap
from cryptography.hazmat.primitives             import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2  import PBKDF2HMAC
from cryptography.hazmat.backends               import default_backend
from cryptography.fernet                        import Fernet

# GLOBAL CONSTANTS
SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
user_input = {}

@log
def get_authentication(use_confirm: bool = False):
    
    #=============INPUT=============#
    username = input("Enter server name: ")
    password = getpass("Enter server password: ")

    #==========VALIDATION===========#
    if username == "": raise RuntimeError("Username cannot be empty... Exiting")
    if password == "": raise RuntimeError("Password cannot be empty... Exiting")

    #=====PASSWORD CONFIRMATION=====#
    if use_confirm:
        retry_pwd = getpass("Confirm password: ")
        if password != retry_pwd: raise ValueError("Incorrect Password!")
    
    global user_input
    user_input = {'username':username, 'password':password}
    
    
@log
def first_start() -> bool:    
    """Checks if server has been previously launched. 
    If no directories are found via CONFIG_URL, start first setup
    """
    returns: bool = False
    
    #--Create ~/.SWIMS directory--#
    if not os.path.exists(SWIMS_URL):
        os.makedirs(SWIMS_URL)
        
    #--Create Login Auth--#
    if not os.path.exists(CONFIG_URL):
        
        print("SWIMS -- One-Time Authentication Prompt")
        
        get_authentication(True)

        #======Salt and Encryption======#
        salt = b"2d69845abcc2e4e176d926e78eeccc6be8e6bba132e1678f73c3873a4bf4c115"
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100_000,
            backend=default_backend()
            )
        fernet  = Fernet(base64.urlsafe_b64encode(kdf.derive(user_input["password"].encode('utf-8'))))
        encrypted_pass = fernet.encrypt(user_input["password"].encode('utf-8'))    
        hashed = bcrypt.hashpw(user_input['password'].encode("utf-8"), bcrypt.gensalt())
        #===============================#
    
        jsonify = {
            'username'  : user_input['username'],
            'salt'      : salt.decode("utf-8"),
            'db_pw'     : encrypted_pass.decode("utf-8"),
            'server_pw' : hashed.decode("utf-8") 
            }
        with open(CONFIG_URL, 'x') as config_file: config_file.write(json.dumps(jsonify, indent=4))
            
        returns = True
        
    return returns 
        
        
@log
def require_login():
    """Runs authentication for the server, force exits when failed"""
    print("SWIMS -- Server Activation Auth")
    
    # --- User Input ---
    get_authentication()
    
    # --- Validation ---
    with open(CONFIG_URL, 'r') as file:
        data = json.loads(file.read())
        
        if data['username'] == user_input["username"] and bcrypt.checkpw(user_input["password"].encode('utf-8'), data['server_pw'].encode('utf-8')):
            print(f"Logged in as {user_input['username']}")
        else:
            print("Wrong login, exiting...")
            exit()


if __name__ == "__main__":
    
    debug_mode = False
    use_memory = False
    use_sqlite = False
    
    # Pa-add description thanks
    parser = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=textwrap.dedent(\
"""SWIMS - A Scalable Warehouse Inventory Management System

Server client for SWIMS
"""))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("-t", "--test-mode", action="store_true", help="runs the application in a test.db sqlite file")
    mode.add_argument("-m", "--memory", action="store_true", help="runs the application in memory")
    
    parser.add_argument("-d", "--debug", action="store_true", help="verbose logging - sets log to DEBUG")
    parser.add_argument("-db", "--init-db", action="store_true")
    args = parser.parse_args()

    if args.debug:
        os.environ["SWIMS_DEBUG_MODE"] = "True"
        set_level(True)
    if args.memory:
        os.environ["SWIMS_USE_MEMORY"] = "True"
    if args.test_mode:
        os.environ["SWIMS_USE_SQLITE"] = "True"        
    if args.init_db:
        os.environ["SWIMS_INIT_DB"] = "True"
    if not first_start():
        require_login()
        
    os.environ["SWIMS_USER"] = user_input["username"]
    os.environ["SWIMS_AUTH"] = user_input["password"]
    os.environ["LAUNCHED_FROM"] = "login"
        
    import uvicorn
    
    uvicorn.run(
        "backend.server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )