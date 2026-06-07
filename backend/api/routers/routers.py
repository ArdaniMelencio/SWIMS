"""Module for all FastAPI Routers and Endpoints"""

from fastapi import (
    HTTPException,
    APIRouter, 
    Depends
    )

from shared.schemas import CreateEmployee, CreateWarehouse, DeleteEmployee, UpdateEmployee, FindWarehouse, Login
from backend.core.exceptions import ( 
    ActiveUserError,
    IncorrectToken,
    InvalidCredentials,
    DomainException,
    NoRecords,
    RecordCreateError,
    RecordExists,
    RecordNotFound,
    RecordUpdateError,
    WarehouseCreateError )
from backend.core.token import PermissionChecker, bearer_scheme, HTTPAuthorizationCredentials
from backend.core.hashing import get_hashed
from backend.api.services import *
from shared.schemas.warehouse_schema import UpdateWarehouse
    



warehouse_router = APIRouter(prefix="/warehouse", tags=["system:warehouse"])
"""Router for all warehouse-related endpoints."""





@warehouse_router.post("/create")
async def create_warehouse(payload : CreateWarehouse, service : WarehouseService = Depends(), authorization = Depends(PermissionChecker("system.warehouse.create"))):
    
    try:
        print(service.model)
        await service.create(payload.model_dump())
#        await create_warehouse_service(payload, db)
        return "Done"
    except RecordExists:
        raise HTTPException(status_code=405, detail="Warehouse record already exists")
    except RecordCreateError:
        raise HTTPException(status_code=405, detail="Attempt to create warehouse failed")
    except Exception as e:
        raise HTTPException(status_code=406, detail=str(e))
        
@warehouse_router.get("/read")
async def read_warehouse(service : WarehouseService = Depends(), authorization  = Depends(PermissionChecker("system.warehouse.read"))):
    """
    Endpoint for reading warehouse list
        
    Returns
    -------
     - List 
         - returns array of Warehouse dicts
        
    Raises
    ------
     - HTTPException
         - 500 -- An internal server error occurs
    """    
    try:
        return await service.list_range()
    except Exception:
        raise HTTPException(status_code=500, detail="Something went wrong with the server")
        
@warehouse_router.post("/update")
async def update_warehouse(payload : UpdateWarehouse, service : WarehouseService = Depends(), authorization = Depends(PermissionChecker("system.warehouse.update"))):
    
    try:
        await service.update(payload.id, payload.model_dump())
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
        
@warehouse_router.post("/delete")
async def delete_warehouse(payload : FindWarehouse, service : WarehouseService = Depends(), authorization = Depends(PermissionChecker("system.warehouse.create"))):
    
    try:
        await service.delete(payload.id)
        return "Done"
    except WarehouseCreateError:
        raise HTTPException(status_code=405, detail="Warehouse creation failed")
        