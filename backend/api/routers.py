"""Module for all FastAPI Routers and Endpoints"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from fastapi import (
    HTTPException,
    APIRouter, 
    Depends, 
    Header )

from shared.schemas import CreateEmployee, FindEmployee, Logout, Login
from shared.authentication import PERMISSION_ENUM

from backend.db.session_helper import get_session, as_session
from backend.db.models import Permission
from backend.core.token import PermissionChecker

from backend.services.employee_services import (
    create_employee_service, 
    delete_employee_service, 
    login_employee_service, 
    read_employees_service  )
from backend.core.exceptions import ( 
    ActiveUserException,
    InvalidCredentialsException,
    EmployeeNotFoundException, 
    CreateEmployeeException, 
    DomainException )
    
auth_router = APIRouter(prefix="/auth", tags=["employees:auth"])
"""Router for all employee authentication-related endpoints."""

employee_router = APIRouter(prefix="/employees", tags=["employees"])
"""Router for all employee-related endpoints."""

service_router = APIRouter(prefix="/service", tags=["service"])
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
    except EmployeeNotFoundException:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    except InvalidCredentialsException:
        raise HTTPException(status_code=401, detail="Invalid Credentials")

@auth_router.get("/refresh")
async def refresh_token():
    return {"details":"Temporarily a GET for testing"}
    pass

@auth_router.post("/logout")
async def logout_employee(logout : Logout, authorization = Header()):
    pass


@employee_router.post("/create")
async def create_employee(payload : CreateEmployee, db : AsyncSession = Depends(as_session), header = Depends(PermissionChecker(PERMISSION_ENUM.CREATE_EMPLOYEE))):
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
        return {"status":201, "details":"employee created successfully"}
    except CreateEmployeeException:
        raise HTTPException(status_code=405, detail="Attempt to create employee failed")
    except DomainException:
        raise HTTPException(status_code=401, detail="Incorrect Entries")
    
@employee_router.get("/employees")
async def read_employees(db : AsyncSession = Depends(as_session), authorization  = Depends(PermissionChecker(PERMISSION_ENUM.READ_EMPLOYEE))):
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
async def delete_employee(employee : FindEmployee, db : AsyncSession = Depends(as_session), authorization = Depends(PermissionChecker(PERMISSION_ENUM.DELETE_EMPLOYEE))):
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
         - 401 -- Any exception
    """
    try:
        await delete_employee_service(employee, db, authorization)
        return f"Successfully Deleted {employee.id}"
    except ActiveUserException:
        raise HTTPException(status_code=405, detail="Selected employee is current user")
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
    
@service_router.get("/permissions") # Deprecated -- To be deleted soon
async def read_permissions():
    async with get_session() as session:
        session.begin()
        data = (await session.execute(select(Permission))).scalars().all()
        
        perms = [{"code":perm.code, "description": perm.description, "resource": perm.resource, "timestamp":perm.created_at} for perm in data]
        return perms
