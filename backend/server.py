from cryptography.hazmat.primitives.kdf.pbkdf2  import PBKDF2HMAC
from cryptography.hazmat.primitives             import hashes
from cryptography.hazmat.backends               import default_backend
<<<<<<< HEAD
from backend.core.hashing                       import compare_password
=======
from backend.core.hashing                       import compare_password, get_hashed
>>>>>>> dev2
from cryptography.fernet                        import Fernet
from backend.api.services.zeroconf_service import get_swims_service, register_swims_service
from shared.log_handler                         import LOG_CONFIG, log, LOG
from contextlib                                 import asynccontextmanager
from sqlalchemy                                 import select
from shared                                     import authentication
from getpass                                    import getpass
from pathlib                                    import Path
from redis.asyncio                              import Redis
import argparse
import textwrap
import base64
import json
import os
import sys
# GLOBAL CONSTANTS
SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
user_input = {}


def get_authentication(use_confirm: bool = False):
    """
    Function to set user_input via user input
    
    Parameters
    ----------
     - use_confirm -- reprompts password for confirmation
    """
    
    # --- User Input --- 
    username = input("Enter server name: ")
    password = getpass("Enter server password: ")

    # --- Validation ---
    if username == "": raise RuntimeError("Username cannot be empty... Exiting")
    if password == "": raise RuntimeError("Password cannot be empty... Exiting")

    # --- Password Confirmation ---
    if use_confirm:
        retry_pwd = getpass("Confirm password: ")
        if password != retry_pwd: raise ValueError("Incorrect Password!")
    
    global user_input
    user_input = {'username':username, 'password':password}
    
    
def generate_password(salt : bytes, password : bytes) -> bytes:
    """Generates a fernet encrypted password
    
    Parameters
    ----------
    salt -- the salt to be used for the PBKDF2HMAC hash
    password -- byte-form of the user password"""
    kdf = PBKDF2HMAC (
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100_000,
            backend=default_backend()
        )
<<<<<<< HEAD
    fernet = Fernet(base64.urlsafe_b64decode(kdf.derive(password)))
=======
    key = base64.urlsafe_b64encode(kdf.derive(password))
    fernet = Fernet(key)
>>>>>>> dev2
    return fernet.encrypt(password)
    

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
    
    os.environ["SWIMS_USER"] = user_input["username"]
    os.environ["SWIMS_AUTH"] = user_input["password"]
    if os.getenv("SWIMS_SERVER_IP") == "0.0.0.0":
        LOG.critical("SERVER IS HOSTED ON [0.0.0.0] - NOT RECOMMENDED FOR PRODUCTION DEPLOYMENT")
    
    from backend.db.engine import init_db
    
    if os.getenv("SWIMS_INIT_DB"):
        super_pass = getpass("Enter Postgres Password [empty if none]: ")
        init_db(user_input, super_pass)

    import uvicorn

    uvicorn.run(
        "backend.server:app",
        host=os.getenv("SWIMS_SERVER_IP", "0.0.0.0"),
        port=int(os.getenv("SWIMS_SERVER_PORT", "8000")),
        reload=True,
        log_level=os.getenv("SWIMS_DEBUG_MODE", "info"),
        log_config=LOG_CONFIG
    )

# ============ UVICORN HANDLED SCRIPT ============ #

import asyncio
from fastapi                     import FastAPI
from pathlib                     import Path

from backend.core.hashing        import get_hashed
from backend.db.session_helper   import *
from backend.db.engine           import launch_engine, get_engine
from backend.db.models           import *
from shared.authentication       import PERMISSIONS
from shared.log_handler          import log

#--GET ENVIRONMENT SETTINGS--#

database_mode = 0           # Default 0 : Use PostgreSQL

if os.getenv("SWIMS_DATABASE_MODE") == "1":
    database_mode = 1
elif os.getenv("SWIMS_DATABASE_MODE") == "2":
    database_mode = 2


user_input = {
    "username" : os.getenv("SWIMS_USER") or "",
    "password" : os.getenv("SWIMS_AUTH") or ""
    }


async def check_employees() -> list:
    """
    Checks if database records are empty
    
    Returns
    -------
     - checks : []
        [0] : bool = if permissions exists
        [1] : bool = if roles exists
        [2] : bool = if employees exists
    """
    async with get_session() as session:
        permissions = (await session.execute(select(Permission))).scalars().all()
        role = (await session.execute(select(Role))).scalars().all()
        employee = (await session.execute(select(Employee))).scalars().all()
        
        checks = [False, False, False]
        
        checks[0] = True if permissions == [] else False
        checks[1] = True if role == [] else False
        checks[2] = True if employee == [] else False
        
        return checks
       
        
async def create_default(args: list):
    """Generates new default records based on its' parameters
    
    Parameters
    ----------
     - args -- requires 3 variables"""
    
    if args[0]:
        
        LOG.info("Initializing default permissions")
        async with get_session() as session:
            
            session.add_all(PERMISSIONS)
            LOG.info("Successfully initialized default permissions")
    
    if args[1]:
        
        LOG.info("Initializing default role")
        async with get_session() as session:            
            
            superadmin = Role(
                id=1,
                name="root admin",
                description="Root Admin, main server control"
            )
            
            permissions = (await session.execute(select(Permission))).scalars().all()
            session.add(superadmin)                
            for permission in permissions:
                session.add(RolePermission(role_id=superadmin.id, permission_code=permission.code))
            
            
            LOG.info(f"Generated role {superadmin.name}")
    
    if args[2]:
        
        LOG.info("Initializing default employee")
        async with get_session() as session:

            employee = Employee(
                id = "root",
                role_id=1,
                name = "root",
                contact="092929931",
                email="ardani@gmail.com",
                pwd_hash=get_hashed("admin123")
            )
            
            session.add(employee)
            
            LOG.info(f"Generated employee account {employee.name} with default password admin123")

    

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan Context Manager of the FastAPI server"""
    
    launch_engine(CONFIG_URL, user_input["password"].encode('utf-8'), database_mode)
    
    async with get_engine().begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await create_default(await check_employees())
    
    app.state.redis = await Redis(host="localhost", port=6379, decode_responses=True)
    app.state.zeroconf_task = asyncio.create_task(register_swims_service())
    
    yield
    
    await get_engine().dispose()
    await app.state.redis.close()
    
    zeroconf_task = getattr(app.state, "zeroconf_task", None)
    if zeroconf_task:
        zeroconf_task.cancel()
        try:
            await zeroconf_task
        except asyncio.CancelledError:
            LOG.warning("Failed to close ZeroConf gracefully")
    
app = FastAPI(lifespan=lifespan)
"""Main SWIMS Application"""

@app.get("/")
async def root():
    """Root location of SWIMS Application, shows server health"""
    return {
        "status": "SWIMS Database is currently running",
        "SQLAlchemy": {
            "Engine" : str(get_engine()),
            "Session": str(get_session())
            },
        "Redis":str(app.state.redis),
        "ZeroConf":str(await get_swims_service())
    }

from backend.api.routers import auth_router, employee_router, warehouse_router, system_router
for router in [employee_router, warehouse_router]:
    system_router.include_router(router)
employee_router.include_router(auth_router)
<<<<<<< HEAD
app.include_router(system_router)
=======
app.include_router(system_router)

""" 
CHECK ROUTES

for route in app.routes:
    print(route.path) """
>>>>>>> dev2
