import argparse
import textwrap
import sys
import os
from getpass import getpass


import uvicorn
    
from shared.log_handler import LOG_CONFIG, LOG



# GLOBAL CONSTANTS
ENV_URL = ".env"
user_input = {}


def first_start() -> bool:
    
    if not os.path.exists(ENV_URL):
        
        print("SWIMS -- One-Time Authentication Prompt")
        
        # --- User Input ---
        database_name = input("Enter database name[default='swims']:\n=>") or "swims"
        database_pass = getpass("Enter database password[default=swims_pass]:\n=>") or "swims_pass"
    
        generated_env = \
f"""
# Database Configuration
DB_USER={database_name}
DB_PASS={database_pass}
DB_HOST=localhost
DB_URL=postgresql+asyncpg://{database_name}:{database_pass}@localhost/swims
"""

        with open(ENV_URL, 'x') as env_file:
            env_file.write(generated_env)
            
        return True
    else:
        return False 
        
def load_env():
    from dotenv import load_dotenv
    load_dotenv()
        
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
    
    first_start()
    load_env()

    if os.getenv("SWIMS_SERVER_IP") == "0.0.0.0":
        LOG.critical("SERVER IS HOSTED ON [0.0.0.0] - NOT RECOMMENDED FOR PRODUCTION DEPLOYMENT")
    
    from backend.db.engine import init_db
    
    if os.getenv("SWIMS_INIT_DB"):
        super_pass = getpass("Enter Postgres Password [empty if none]: ")
        init_db({"username":os.getenv("DB_NAME", "swims"), "password":os.getenv("DB_PASS", "swims_pass")}, super_pass)
 
    uvicorn.run(
        "backend.app:app",
        host=os.getenv("SWIMS_SERVER_IP", "localhost"),
        port=int(os.getenv("SWIMS_SERVER_PORT", "6700")),
        reload=True,
        log_level=os.getenv("SWIMS_DEBUG_MODE", "info"),
        log_config=LOG_CONFIG
    )