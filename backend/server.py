from backend.db.engine           import create_database, launch_engine, get_engine, user_exists
from backend.db.session_helper   import *
from backend.db.models           import *
from shared.log_handler          import log, set_level
from fastapi                     import FastAPI
from pathlib                     import Path
import os, bcrypt, getpass

#--ON LAUNCH CHECK--#
if not os.getenv("LAUNCHED_FROM") == "login":
    exit() 

#--GLOBAL CONSTANTS--#
SWIMS_URL  = Path.home() / ".SWIMS"
CONFIG_URL = SWIMS_URL / "config"
user_input = {
    "username" : str(os.getenv("SWIMS_USER")),
    "password" : str(os.getenv("SWIMS_AUTH"))
}
use_memory = True if os.getenv("SWIMS_USE_MEMORY")=="True" else False
use_sqlite = True if os.getenv("SWIMS_USE_SQLITE")=="True" else False


#--SET DEBUG MODE--#
if os.getenv("SWIMS_DEBUG_MODE"):
    set_level(True)
    


launch_engine(CONFIG_URL, user_input["password"].encode('utf-8'), use_memory, use_sqlite)
start_session()
Base.metadata.create_all(get_engine())

if os.getenv("SWIMS_INIT_DB"):
    super_pass = getpass.getpass("Enter Postgres Password [empty if none]: ")
    if not user_exists(user_input, super_pass):
        create_database(user_input, super_pass)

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

create_default(check_employees())

app = FastAPI()

@app.get("/")
def root():
    return {
        "status":"SWIMS Database is currently running"
    }

from backend.services.user_services import user_router
app.include_router(user_router, prefix="")
    
@app.get("/health")
def check_if_running():
    
    return {
        "engine": str(get_engine()),
        "session": str(get_session())
    }