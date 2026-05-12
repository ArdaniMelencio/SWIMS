from backend.db.session_helper                  import get_session, start_session
from backend.db.engine                          import create_database, launch_engine, get_engine, user_exists
from backend.db.models                          import *

from shared.log_handler                         import log, set_level

from cryptography.hazmat.primitives.kdf.pbkdf2  import PBKDF2HMAC
from cryptography.hazmat.primitives             import hashes
from cryptography.hazmat.backends               import default_backend
from cryptography.fernet                        import Fernet

from pathlib                                    import Path

import os, base64, argparse, textwrap, bcrypt, getpass, json


# GLOBAL CONSTANTS
SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
    
# GLOBAL VARIABLE
user_input = {}
    
    
@log
def get_authentication(use_confirm: bool = False):
    
    #=============INPUT=============#
    username = input("Enter server name: ")
    password = getpass.getpass("Enter server password: ")

    #==========VALIDATION===========#
    if username == "": raise RuntimeError("Username cannot be empty... Exiting")
    if password == "": raise RuntimeError("Password cannot be empty... Exiting")

    #=====PASSWORD CONFIRMATION=====#
    if use_confirm:
        retry_pwd = getpass.getpass("Confirm password: ")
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


@log
def check_employees() -> list:

    with get_session() as session:
        permissions = session.query(Permission).all()
        role = session.query(Role).all()
        employee = session.query(Employee).all()
        
        checks = [False, False, False]
        
        checks[0] = True if permissions == [] else False
        checks[1] = True if role == [] else False
        checks[2] = True if employee == [] else False
        
        return checks
        
        
@log
def create_default(args: list):
    
    if args[0]:
        with get_session() as session:
            print("Initializing default permissions")
        
            permissions = [
                
                #  ###### SYSTEMS ######  # 
                
                ## Employee CRUD
                Permission(code="system.employee.create", resource="employee", action="create", category="system"),
                Permission(code="system.employee.read"  , resource="employee", action="read",   category="system"),
                Permission(code="system.employee.update", resource="employee", action="update", category="system"),
                Permission(code="system.employee.delete", resource="employee", action="delete", category="system"),

                # Platform CRUD
                Permission(code="system.platform.create", resource="platform", action="create", category="system"),
                Permission(code="system.platform.read", resource="platform", action="read", category="system"),
                Permission(code="system.platform.update", resource="platform", action="update", category="system"),
                Permission(code="system.platform.delete", resource="platform", action="delete", category="system"),
                
                # Product CRUD
                Permission(code="inventory.product.create", resource="product", action="create", category="inventory"),
                Permission(code="inventory.product.read", resource="product", action="read", category="inventory"),
                Permission(code="inventory.product.update", resource="product", action="update", category="inventory"),
                Permission(code="inventory.product.delete", resource="product", action="delete", category="inventory"),
                
                # Display Permissions
                Permission(code="inventory.summary.generate", resource="summary", action="generate", category="inventory"),
                Permission(code="inventory.summary.display", resource="summary", action="display", category="inventory")

            ]
            
            session.add_all(permissions)
            print("Successfully initialized default permissions")
    
    if args[1]:
        with get_session() as session:            
            print("Initializing default role")
            
            superadmin = Role(
                id=1,
                name="root admin",
                description="Root Admin, main server control"
            )
            
            permissions = session.query(Permission)
            
            session.add(superadmin)                
            for permission in permissions:
                session.add(RolePermission(role_id=superadmin.id, permission_code=permission.code))
            
            print(f"Generated role {superadmin.name} with roles {superadmin.role_permission}")
    
    if args[2]:
        with get_session() as session:
            print("Initializing default employee")
            
            pass_hash = bcrypt.hashpw(b"admin123", bcrypt.gensalt()).decode('utf-8')

            employee = Employee(
                id = "ADMIN001",
                role_id=1,
                name = "root",
                contact="092929931",
                email="ardani@gmail.com",
                pwd_hash=pass_hash
            )
            
            session.add(employee)
            
            print(f"Generated employee account {employee.name} with default password admin123")
        
            check = session.query(Employee).filter(Employee.name == "root").one()
            print("Account: " + str(check) + "\n" + "Role: " + check.role.name)


@log
def start_server(use_memory, use_sqlite:bool=False):
    """Starts the pre-requisites to each backend modules
    
    Starts:
     - SQLAlchemy Engine
     - SQLAlchemy Session
     #### Pending ####
     - Flask API
     - Zeroconf setup"""
     
    # --- SQLAlchemy ---
    
    launch_engine(CONFIG_URL, user_input["password"].encode('utf-8'), use_memory, use_sqlite)
    start_session()
    Base.metadata.create_all(get_engine())
    
    # --- Flask API ---
    
    # --- ZeroConf ---

@log
def init_database():
    super_pass = getpass.getpass("Enter Postgres Password [empty if none]: ")
    if not user_exists(user_input, super_pass):
        create_database(user_input, super_pass)

if __name__ == "__main__":
    
    global use_memory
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
        set_level(debug_mode=True)

    if args.memory:
        use_memory = True
    if args.test_mode:
        use_sqlite = True
            
    if not first_start():
        require_login()

    if args.init_db:
        init_database()

    start_server(use_memory, use_sqlite)
    
    # Creates default admin employee
    create_default(check_employees())