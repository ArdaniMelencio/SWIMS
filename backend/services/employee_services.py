from datetime                       import datetime

from sqlalchemy.ext.asyncio         import AsyncSession
from sqlalchemy.exc                 import IntegrityError
from sqlalchemy.orm                 import selectinload
from sqlalchemy                     import select, update

from backend.core.exceptions        import (
    InvalidCredentialsException,
    EmployeeNotFoundException, 
    CreateEmployeeException, 
    ActiveUserException, 
    DomainException
    )
from backend.core.token             import store_session, create_token, new_jti
from backend.core.hashing           import compare_password
from backend.core.hashing           import get_hashed
from backend.db.models              import Employee, Role, RolePermission
from shared.schemas                 import CreateEmployee, FindEmployee, Login, UpdateEmployee


async def login_employee_service(user_input : Login, session : AsyncSession):
    """
    Employee log-in function, 
    only logs in if payload employee exists
    
    Parameters
    ----------
     - user_input : Login
         - Incoming json payload to login
        
    Returns
    -------
     - Dict 
         - Contains access_token, refresh_token, and token_type
        
    Raises
    ------
     - EmployeeNotFoundException(id)
     - InvalidCredentialsException
    """    
    login = (await session.execute(
                select(Employee)
                    .filter(Employee.id == user_input.id)
                    .options(selectinload(Employee.role).
                        selectinload(Role.role_permission).
                        selectinload(RolePermission.permission))
                    .order_by(Employee.id))
            ).scalar_one_or_none()
    
    
    if not login:
        raise EmployeeNotFoundException(user_input.id)
    if not compare_password(login.pwd_hash, user_input.password):
        raise InvalidCredentialsException
    
    user_claims = {
        "emp_id": user_input.id, 
        "jti": await new_jti()
        }

    access_token = await create_token(user_claims, "access")
    refresh_token = await create_token(user_claims, "refresh")
    
    permissions = {}
    for role_perm in login.role.role_permission:
        permissions.update({role_perm.permission.code: {
            "resource":role_perm.permission.resource,
            "action":role_perm.permission.action,
            "category":role_perm.permission.category
        }})
        
    await store_session(user_claims['jti'], user_claims['emp_id'], permissions)
    await session.execute(update(Employee).where(Employee.id == user_input.id).values(last_login=datetime.now()).returning(Employee.last_login))
    
    return {"access_token":access_token, "refresh_token":refresh_token, "token_type":"bearer"}
  
    
async def create_employee_service(employee : CreateEmployee, session : AsyncSession):
    """
    Creates a new employee, raises an error if SQLAlchemy experiences an internal error
    
    Arguments
    ---------
     - employee : CreateEmployee
         - Incoming json payload containing new id and hash
        
    Raises
    ------
     - CreateEmployeeException
    """
    
    if await session.scalar(select(Employee).where(Employee.id == employee.employee_id)):
        raise CreateEmployeeException
    
    try:
        session.add(Employee(
            id=employee.employee_id,
            role_id=employee.role_id,
            name=employee.name,
            pwd_hash=get_hashed(employee.password),
            contact=employee.contact,
            email=employee.email,
            status="Active"
        ))
    except IntegrityError as e:
        raise CreateEmployeeException from e


async def read_employees_service(session : AsyncSession):
    """
    Reads employee list, including permissions
        
    Returns
    -------
     - List 
         - returns array of Employee dicts
            - or
         - error dict if no employees in database
    """    
        
    result = await session.execute(
        select(Employee)
        .options(
            selectinload(Employee.role).
            selectinload(Role.role_permission).
            selectinload(RolePermission.permission)
        ).order_by(Employee.id)
    )
    
    session_data = result.scalars().all()
    
    employee_data = [{
        "id"  : employee.id,
        "name" : employee.name,
        "contact" : employee.contact,
        "email" : employee.email,
        "role" : employee.role.name,
        "permissions" : [permission.permission for permission in employee.role.role_permission]} for employee in session_data]
            
    return employee_data if employee_data != [] else {"Error":"No Employees in Database"}

async def update_employee_service(employee : UpdateEmployee, session : AsyncSession):
    
    await session.execute(update(Employee).where(Employee.id == employee.employee_id).values(updated_at=datetime.now(), name= employee.name or Employee.name, contact= employee.contact or Employee.contact, email=employee.email or Employee.email).returning(Employee.updated_at, Employee.name, Employee.contact, Employee.email))
    

async def delete_employee_service(employee : FindEmployee, session : AsyncSession, user_info):
    """
    Deletes selected employee from the database,
    raises error if selected employee is current employee
    
    Arguments
    ---------
     - employee : FindEmployee
         - Incoming json payload containing id
        
    Returns
    -------
     - DomainException
         - If no header
     - ActiveUserException
         - If selected employee is current employee
    """
        
    if user_info == None:
        raise DomainException
    
    if employee.id == user_info["emp_id"]:
        raise ActiveUserException
    
    result = (await session.execute(select(Employee).where(Employee.id == employee.id))).scalar_one_or_none()

    if result == None:
        raise EmployeeNotFoundException(employee.id)
    
    await session.delete(result)
