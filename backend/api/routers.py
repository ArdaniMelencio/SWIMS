"""Module for all FastAPI Routers and Endpoints"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from fastapi import (
    HTTPException,
    APIRouter, 
    Depends, 
    Header )

from backend.services.warehouse_services import create_warehouse_service
from shared.schemas import CreateEmployee, CreateWarehouse, FindEmployee, FindWarehouse, Logout, Login

from backend.db.session_helper import get_session, as_session
from backend.db.models import Permission
from backend.core.token import PermissionChecker

from backend.services.employee_services import (
    create_employee_service, 
    delete_employee_service, 
    login_employee_service, 
    read_employees_service  )
from backend.services.warehouse_services import (
    create_warehouse_service,
    read_warehouse_service,
    delete_warehouse_service
)
from backend.core.exceptions import ( 
    ActiveUserError,
    EmployeeCreateError,
    InvalidCredentials,
    EmployeeNotFound, 
    EmployeeCreateError, 
    DomainException,
    WarehouseCreateError )
    
auth_router = APIRouter(prefix="/auth", tags=["system:employees:auth"])
"""Router for all employee authentication-related endpoints."""

employee_router = APIRouter(prefix="/employees", tags=["system:employees"])
"""Router for all employee-related endpoints."""

warehouse_router = APIRouter(prefix="/warehouse", tags=["system:warehouse"])
"""Router for all warehouse-related endpoints."""

system_router = APIRouter(prefix="/system", tags=["system"])
"""Router for all service-related endpoints."""

@auth_router.post("/login")
async def login_employee(payload : Login, db : AsyncSession = Depends(as_session)):
    """
    Endpoint for employee log-in
    
    Parameters
    ----------
     - payload: Login
         - Incoming json payload to login
        
    Returns
    -------
     - Dict 
         - Contains access_token, refresh_token, and token_type
        
    Raises
    ------
     - HTTPException
         - 404 -- no employee is found in the database
         - 401 -- login credential is invalid
    """    
    try:
        value = await login_employee_service(payload, db)
        return value
    except EmployeeNotFound:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    except InvalidCredentials:
        raise HTTPException(status_code=401, detail="Invalid Credentials")

@auth_router.get("/refresh")
async def refresh_token():
    return {"details":"Temporarily a GET for testing"}
    pass

@auth_router.post("/logout")
async def logout_employee(logout : Logout, authorization = Header()):
    pass


@employee_router.post("/create")
async def create_employee(payload : CreateEmployee, db : AsyncSession = Depends(as_session), header = Depends(PermissionChecker("system.employee.create"))):
    """
    Endpoint for employee creation
    
    Arguments
    ---------
     - payload : CreateEmployee
         - Incoming json payload containing new id and hash
        
    Returns
    -------
     - Dict
         - status code and details
        
    Raises
    ------
     - HTTPException
         - 405 -- Failed create attempt
         - 401 -- Incorrect entries
    """
    try:
        await create_employee_service(payload, db)
        return {"details":"employee created successfully"}
    except EmployeeCreateError:
        raise HTTPException(status_code=405, detail="Attempt to create employee failed")
    except DomainException:
        raise HTTPException(status_code=406, detail="Incorrect Entries")
    
@employee_router.get("/read")
async def read_employees(db : AsyncSession = Depends(as_session), authorization  = Depends(PermissionChecker("system.employee.read"))):
    """
    Endpoint for reading employee list
        
    Returns
    -------
     - List 
         - returns array of Employee dicts
        
    Raises
    ------
     - HTTPException
         - 500 -- An internal server error occurs
    """    
    try:
        return await read_employees_service(db)
    except Exception:
        raise HTTPException(status_code=500, detail="Something went wrong with the server")

@employee_router.post("/delete")
async def delete_employee(employee : FindEmployee, db : AsyncSession = Depends(as_session), authorization = Depends(PermissionChecker("system.employee.delete"))):
    """
    Endpoint for deleting employee
    
    Arguments
    ---------
     - payload : FindEmployee
         - Incoming json payload containing id
        
    Returns
    -------
     - HTTPException
         - 405 -- If selected employee is current employee
         - 403 -- If selected employee does not exist
         - 401 -- Any exception
    """
    try:
        await delete_employee_service(employee, db, authorization)
        return f"Successfully Deleted {employee.id}"
    except ActiveUserError:
        raise HTTPException(status_code=405, detail="Selected employee is current user")
    except EmployeeNotFound:
        raise HTTPException(status_code=403, detail="Selected employee does not exist")
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
    

@warehouse_router.post("/create")
async def create_warehouse(payload : CreateWarehouse, db : AsyncSession = Depends(as_session), authorization = Depends(PermissionChecker("system.warehouse.create"))):
    
    try:
        await create_warehouse_service(payload, db)
        return "Done"
    except WarehouseCreateError:
        raise HTTPException(status_code=405, detail="Warehouse creation failed")
        
@warehouse_router.get("/read")
async def read_warehouse(db : AsyncSession = Depends(as_session), authorization  = Depends(PermissionChecker("system.warehouse.read"))):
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
        return await read_warehouse_service(db)
    except Exception:
        raise HTTPException(status_code=500, detail="Something went wrong with the server")
        
@warehouse_router.post("/delete")
async def delete_warehouse(payload : FindWarehouse, db : AsyncSession = Depends(as_session), authorization = Depends(PermissionChecker("system.warehouse.create"))):
    
    try:
        await delete_warehouse_service(payload, db)
        return "Done"
    except WarehouseCreateError:
        raise HTTPException(status_code=405, detail="Warehouse creation failed")
        