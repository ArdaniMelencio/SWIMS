# ============ UVICORN HANDLED SCRIPT ============ #

import os
import asyncio

from contextlib                  import asynccontextmanager

from redis.asyncio               import Redis
from sqlalchemy                  import select
from fastapi                     import FastAPI

from backend.api.routers import stock_in_router
from backend.api.services.zeroconf_service import get_swims_service, register_swims_service
from backend.db.session_helper   import *
from backend.core.hashing        import get_hashed
from backend.db.engine           import launch_engine, get_engine
from backend.db.models           import *

from shared.authentication       import PERMISSIONS
from shared.log_handler          import LOG

#--GET ENVIRONMENT SETTINGS--#


database_mode = int(os.getenv("SWIMS_DATABASE_MODE", "0")) # Default 0 : Use PostgreSQL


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
        warehouse = (await session.execute(select(Warehouse))).scalars().all()
        supplier  = (await session.execute(select(Supplier))).scalars().all()
        checks = []
        
        for item in [permissions, role, employee, warehouse, supplier]:
            checks.append(True if item==[] else False)
        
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

            employee_role = Role(
                id=2,
                name="employee",
                description="Default Employee Role"
            )

            permissions = (await session.execute(select(Permission).where(Permission.category != "system"))).scalars().all()
            session.add(employee_role)
            for permission in permissions:
                session.add(RolePermission(role_id=employee_role.id, permission_code=permission.code))
    
    if args[2]:
        
        LOG.info("Initializing default employee")
        async with get_session() as session:

            admin = Employee(
                id="root",
                role_id=1,
                name="root",
                email="root@swims.local",
                pwd_hash=get_hashed("admin123")
            )
            
            session.add(admin)
            LOG.info(f"Generated admin account {admin.name} with default password admin123")
            
            employee = Employee(
                id="EMP001",
                role_id=2,
                name="Employee 1",
                email="employee@swims.local",
                pwd_hash=get_hashed("admin123")
            )

            session.add(employee)
            LOG.info(f"Generated admin account {employee.name} with default password admin123")

    if args[3]:
        
        LOG.info("Initializing default warehouse")
        async with get_session() as session:
            
            warehouse = Warehouse(
                address= "dummy address",
                contact="09398239182",
                capacity=50_000
            )
            session.add(warehouse)
            
            LOG.info(f"Generated default warehouse")
            
    if args[4]:
        
        LOG.info("Initializing default supplier")
        async with get_session() as session:
            
            supplier = Supplier(
                location="China",
                name="TallowProd.inc"
            )
            session.add(supplier)
            
            LOG.info(f"Generated default supplier")

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan Context Manager of the FastAPI server"""
    
    DB_URL = os.getenv("DB_URL", "Null")
    try:
        launch_engine(DB_URL, database_mode=database_mode)
    except Exception as e:
        print(e)
    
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

from backend.api.routers import *
employee_router.include_router(auth_router)
for router in [employee_router, warehouse_router, role_router, product_router]:
    system_router.include_router(router)
for router in [stock_in_router, stock_out_router, stock_pull_router]:
    inventory_router.include_router(router)
app.include_router(system_router)
app.include_router(inventory_router)
app.include_router(rts_router)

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
        "ZeroConf":str(await get_swims_service()),
        "Routers":str(app.routes)
    }

