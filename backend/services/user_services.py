import datetime
from sqlalchemy import insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session, selectinload
from backend.core.exceptions import ActiveUserException, DomainException, InvalidCreation, InvalidCredentialsException, UserNotFoundException
from backend.db.models import Employee, Role, RolePermission
from backend.db.session_helper import get_session
from backend.core.hashing import compare_password
from shared.schemas import CreateEmployee, FindEmployee, Login, UpdateEmployee


async def login_employee_service(user_input : Login, session : AsyncSession):
    
    login = (await session.execute(select(Employee).filter(Employee.id == user_input.id))).scalar_one_or_none()
    
    if not login:
        raise UserNotFoundException(user_input.id)
    if not compare_password(login.pwd_hash, user_input.password):
        raise InvalidCredentialsException()
    
    await session.execute(update(Employee).where(Employee.id == user_input.id).values(last_login=datetime.datetime.now()).returning(Employee.last_login))
    
    return login.id
    
    
async def create_employee_service(employee : CreateEmployee, session : AsyncSession):
    
    session.add(Employee(
        id=employee.employee_id,
        role_id=employee.role_id,
        name=employee.name,
        pwd_hash=employee.password,
        contact=employee.contact,
        email=employee.email,
        status="Active"
    ))
    return employee


async def read_employees_service(session : AsyncSession):
    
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
            
    return employee_data

async def update_employee_service(employee : UpdateEmployee, session : AsyncSession):
    
    await session.execute(update(Employee).where(Employee.id == employee.employee_id).values(updated_at=datetime.datetime.now(), name= employee.name or Employee.name, contact= employee.contact or Employee.contact, email=employee.email or Employee.email).returning(Employee.updated_at, Employee.name, Employee.contact, Employee.email))
    

async def delete_employee_service(employee : FindEmployee, session : AsyncSession, user_info : str):
    
    if employee.id == user_info:
        raise ActiveUserException()
    
    result = (await session.execute(select(Employee).where(Employee.id == employee.id))).scalar_one_or_none()
    
    
    await session.delete(result)
