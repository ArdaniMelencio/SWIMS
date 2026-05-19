from cryptography.hazmat.primitives.kdf.pbkdf2  import PBKDF2HMAC
from cryptography.hazmat.primitives             import hashes
from cryptography.hazmat.backends               import default_backend
from backend.core.hashing                       import compare_password
from cryptography.fernet                        import Fernet
from shared.log_handler                         import log, set_level
from contextlib                                 import asynccontextmanager
from sqlalchemy                                 import select
from shared                                     import authentication
from getpass                                    import getpass
from pathlib                                    import Path
from getpass                                    import getpass
from redis.asyncio                              import Redis
import argparse
import textwrap
import base64
import json
import os

# GLOBAL CONSTANTS
SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
user_input = {}

@log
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
    
    
@log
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
    fernet = Fernet(base64.urlsafe_b64decode(kdf.derive(password)))
    return fernet.encrypt(password)
    
    
@log
def first_start() -> bool:    
    """
    Checks if server has been previously launched and sets up if first launch. 
    
    Returns
    -------
     - bool -- True if first launch, False if not
    """
    
    if not os.path.exists(SWIMS_URL):
        os.makedirs(SWIMS_URL)
        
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
        
        
@log
def require_login():
    """Runs authentication for the server, force exits when failed"""
    
    print("SWIMS -- Server Activation Auth")
    
    # --- User Input ---
    get_authentication()
    
    # --- Validation ---
    with open(CONFIG_URL, 'r') as file:
        data = json.loads(file.read())
        
        if data['username'] == user_input["username"] and compare_password(data['server_pw'], user_input["password"]):
            print(f"Logged in as {user_input['username']}")
        else:
            print("Wrong login, exiting...")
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
    mode.add_argument("-t", "--test-mode", action="store_true", help="runs the application in a test.db sqlite file")
    mode.add_argument("-m", "--memory", action="store_true", help="runs the application in memory")

    parser.add_argument("-d", "--debug", action="store_true", help="verbose logging - sets log to DEBUG")
    parser.add_argument("-i", "--init-db", action="store_true")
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
    
    from backend.db.engine import user_exists, create_database
    
    if os.getenv("SWIMS_INIT_DB"):
        super_pass = getpass("Enter Postgres Password [empty if none]: ")
        if not user_exists(user_input, super_pass):
            create_database(user_input, super_pass)
    
    import uvicorn

    uvicorn.run(
        "backend.server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

# ============ UVICORN HANDLED SCRIPT ============ #

from fastapi                     import FastAPI
from pathlib                     import Path

from backend.core.hashing        import get_hashed
from backend.db.session_helper   import *
from backend.db.engine           import launch_engine, get_engine
from backend.db.models           import *
from shared.authentication       import PERMISSIONS
from shared.log_handler          import log

#--SET DEBUG MODE--#
if os.getenv("SWIMS_DEBUG_MODE"):
    set_level(True)

#--GET ENVIRONMENT SETTINGS--#
use_memory = True if os.getenv("SWIMS_USE_MEMORY")=="True" else False
use_sqlite = True if os.getenv("SWIMS_USE_SQLITE")=="True" else False
user_input = {
    "username" : os.getenv("SWIMS_USER") or "",
    "password" : os.getenv("SWIMS_AUTH") or ""
    }


@log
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
       
        
@log
async def create_default(args: list):
    """Generates new default records based on its' parameters
    
    Parameters
    ----------
     - args -- requires 3 variables"""
    
    if args[0]:
        
        print("Initializing default permissions")
        async with get_session() as session:
            
            session.add_all(PERMISSIONS)
            print("Successfully initialized default permissions")
    
    if args[1]:
        
        print("Initializing default role")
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
            
            print(f"Generated role {superadmin.name} with roles {superadmin.role_permission}")
    
    if args[2]:
        
        print("Initializing default employee")
        async with get_session() as session:

            employee = Employee(
                id = "ADMIN001",
                role_id=1,
                name = "root",
                contact="092929931",
                email="ardani@gmail.com",
                pwd_hash=get_hashed("admin123")
            )
            
            session.add(employee)
            
            print(f"Generated employee account {employee.name} with default password admin123")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan Context Manager of the FastAPI server"""
    
    launch_engine(CONFIG_URL, user_input["password"].encode('utf-8'), use_memory, use_sqlite)
    
    async with get_engine().begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await create_default(await check_employees())
    
    app.state.redis = await Redis(host="localhost", port=6379, decode_responses=True)
    
    yield
    
    await get_engine().dispose()
    await app.state.redis.close()
    
app = FastAPI(lifespan=lifespan)
"""Main SWIMS Application"""

@app.get("/")
async def root():
    return {
        "status": "SWIMS Database is currently running",
        "engine": str(get_engine()),
        "session": str(get_session()),
        "redis":str(app.state.redis)
    }

from backend.api.routers import employee_router, auth_router
employee_router.include_router(auth_router)
app.include_router(employee_router)