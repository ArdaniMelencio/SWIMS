from typing import Any, Optional, Sequence

from fastapi import (
    HTTPException,
    APIRouter, 
    Depends
    )

from backend.core.exceptions import ( 
    ActiveUserError,
    DomainException,
    NoRecords,
    RecordCreateError,
    RecordExists,
    RecordNotFound,
    RecordUpdateError )
from backend.core.token import PermissionChecker
from backend.core.hashing import get_hashed
from backend.api.services import *

from shared.log_handler import LOG
from shared.schemas import CreateEmployee, DeleteEmployee, UpdateEmployee

employee_router = APIRouter(prefix="/employees", tags=["system:employees"])
"""Router for all employee-related endpoints."""

@employee_router.post("/create")
async def create_employee(
    payload : CreateEmployee, service : EmployeeService = Depends(), 
    authorization = Depends(PermissionChecker("system.employee.create"))) -> dict:
    """
    Endpoint for employee creation
    
    Parameters
    ----------
     - payload : CreateEmployee
         - Incoming json payload containing new id and hash
        
    Returns
    -------
     - dict
         - status code and details
        
    Raises
    ------
     - HTTPException
         - 405 -- Failed create attempt
         - 406 -- Incorrect entries
    """
    try:
        payload.pwd_hash = get_hashed(payload.pwd_hash)
        await service.create(payload.model_dump())
        return {"details":"Employee created successfully"}
    except RecordExists as e:
        LOG.warning(e)
        raise HTTPException(status_code=405, detail="Employee record already exists")
    except RecordCreateError as e:
        LOG.critical(e)
        raise HTTPException(status_code=405, detail="Attempt to create employee failed")
    except DomainException as e:
        LOG.critical(e)
        raise HTTPException(status_code=406, detail="Incorrect Entries")
    
@employee_router.get("/read")
async def read_employees(service : EmployeeService = Depends()) -> Sequence:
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
        return await service.read()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=500, detail=str(e))
    
@employee_router.post("/update")
async def update_employee(
    employee : UpdateEmployee, service : EmployeeService = Depends(), 
    authorization = Depends(PermissionChecker("system.employee.update"))) -> Optional[Any]:
    """
    Endpoint for updating employe data
    
    Parameters
    ----------
     - employee : UpdateEmployee
     
    Returns
    -------
     - Optional[ModelType]
     
    Raises
    ------
     - HTTPException
         - 403 -- selected employee does not exist
         - 405 -- failed to update employee record
    """
    try:
        return await service.update(employee.id, employee.model_dump())
    except NoRecords:
        raise HTTPException(status_code=403, detail="Selected employee does not exist")
    except RecordUpdateError:
        raise HTTPException(status_code=500, detail="Failed to update employee record")

@employee_router.post("/delete")
async def delete_employee(
    employee : DeleteEmployee, service : EmployeeService = Depends(), 
    authorization = Depends(PermissionChecker("system.employee.delete"))):
    """
    Endpoint for deleting employee
    
    Parameters
    ----------
     - payload : DeleteEmployee
         - Incoming json payload containing id
        
    Raises
    ------
     - HTTPException
         - 405 -- If selected employee is current employee
         - 403 -- If selected employee does not exist
         - 401 -- Any exception
    """
    try:
        await service.delete(employee.id, authorization=authorization)
    except ActiveUserError:
        raise HTTPException(status_code=405, detail="Selected employee is current user")
    except RecordNotFound as e:
        raise HTTPException(status_code=403, detail="Selected employee does not exist")
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to delete employee")