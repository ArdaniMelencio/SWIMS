# Backend Modules
from backend.db.engine import launch_engine, get_engine

# Shared Modules
from shared.log_handler import log, set_level
from shared.authentication import requires

# File path
from pathlib import Path
import os, time, sys

# Auth and Encryption
from cryptography.fernet import Fernet
import bcrypt, getpass, json

SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
    
@log
def first_start() -> bool:    
    """
    Checks if server has been previously launched and sets up if first launch. 
    
    Returns
    -------
     - bool -- True if first launch, False if not
    """
    
    if not os.path.exists(SWIMS_URL):
        LOG.warning("SWIMS main directory does not exist, creating...")
        os.makedirs(SWIMS_URL)
        LOG.info(f"Created SWIMS directory at [{SWIMS_URL}]")
        
        
    if not os.path.exists(CONFIG_URL):
        
        print("SWIMS -- One-Time Authentication Prompt")
        
        # --- User Input ---
        get_authentication(True)

        # --- Encryption ---
        salt = b"2d69845abcc2e4e176d926e78eeccc6be8e6bba132e1678f73c3873a4bf4c115"
        encrypted_pass = generate_password(salt, user_input["password"].encode('utf-8'))   
        
        # --- Write to Disk ---
        jsonify = {
            'username'  : user_input['username'],
            'salt'      : salt.decode("utf-8"),
            'db_pw'     : encrypted_pass.decode("utf-8"),
            'server_pw' : get_hashed(user_input["password"])
            }
        with open(CONFIG_URL, 'x') as config_file: config_file.write(json.dumps(jsonify, indent=4))
            
        return True
    else:
        return False 
        
        
def require_login():
    """Runs authentication for the server, force exits when failed"""
    
    print("SWIMS -- Server Activation Auth")
    
    # --- User Input ---
    get_authentication()
    
    # --- Validation ---
    with open(CONFIG_URL, 'r') as file:
        data = json.loads(file.read())
        
        if data['username'] == user_input["username"] and compare_password(data['server_pw'], user_input["password"]):
            LOG.info(f"Logged in as {user_input['username']}")
        else:
            LOG.critical("Wrong login, exiting...")
            exit()
            
    
    
if __name__ == "__main__":
    
    debug_mode = False
    use_memory = False
    use_sqlite = False

    parser = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=textwrap.dedent(\
"""SWIMS - A Scalable Warehouse Inventory Management System. 

Server client for SWIMS. Runs using a postgresql+(psycopg & asyncpg) database server and FastAPI with ZeroConf
"""))
    
    mode = parser.add_mutually_exclusive_group()
    parser.add_argument("-i", "--init-db", action="store_true", help="initiates database, must be run on first launch")
    parser.add_argument("-d", "--debug", action="store_true", help="verbose logging - sets log to DEBUG")
    parser.add_argument("-I", "--ip-address", type=str, default="0.0.0.0", help="server IP ADDRESS (Default: 0.0.0.0)")
    parser.add_argument("-P", "--port", type=int, help="server PORT (Default: 8000)")
    mode.add_argument("-t", "--test-mode", action="store_true", help="runs the application in a test.db sqlite file")
    mode.add_argument("-m", "--memory", action="store_true", help="runs the application in memory")
    args = parser.parse_args()



    if args.init_db:
        os.environ["SWIMS_INIT_DB"] = "True"
        
        if any([
            args.debug,
            args.test_mode,
            args.memory,
            '--ip-address' in sys.argv,
            '-I' in sys.argv,
            '--port' in sys.argv,
            '-P' in sys.argv
        ]):
            parser.error("--init cannot be combined with any other option.")
        
    if args.debug:
        os.environ["SWIMS_DEBUG_MODE"] = "debug"
    if args.memory:
        os.environ["SWIMS_DATABASE_MODE"] = "1"
    if args.test_mode:
        os.environ["SWIMS_DATABASE_MODE"] = "2"        
    if args.ip_address:
        os.environ["SWIMS_SERVER_IP"] = args.ip_address
    if args.port:
        os.environ["SWIMS_SERVER_PORT"] = str(args.port)
    
    print(
"""\033[33m
                ▄█████▀▀      
            ▄▄██████▄         ████████  ██      ██ ██ ██      ██  ████████
           █                 ██      ██ ██      ██ ██ ███    ███ ██      ██
            ▀▀▀▀▀▀▀▀█▄       ██         ██  ██  ██ ██ ████  ████ ██        
            ▄▄       █        ████████  ██ ████ ██ ██ ██ ████ ██  ████████
        ▄ ▄██▀ ██████▀               ██ ████  ████ ██ ██  ██  ██         ██
      ▄██ ▀▀▀ ██████         ██      ██ ███    ███ ██ ██      ██ ██      ██
    ▄█████████▀▀▀▀▀           ████████  ██      ██ ██ ██      ██  ████████
   ██████████ ▄█████▀        ______________________________________________
    ▀▀▀▀▀▀▀▀  ▀▀▀▀           SCALABLE WAREHOUSE INVENTORY MANAGEMENT SYSTEM
\033[0m"""
    )
    
    if not first_start():
        require_login()
    
    launch_engine(CONFIG_URL, use_memory=use_memory)
    
    print(get_engine())
    
    from backend.db import models