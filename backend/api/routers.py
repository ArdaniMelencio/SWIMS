from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session, exc
from backend.core.exceptions import DomainException, UserNotFoundException
from backend.db.models import Employee, Permission
from backend.db.session_helper import as_session, get_session
from fastapi import APIRouter, Depends, HTTPException, Header

from backend.services.user_services import create_employee_service, delete_employee_service, login_employee_service, read_employees_service
from shared.authentication import get_hashed
from shared.schemas import FindEmployee, Login, CreateEmployee
import json

employee_router = APIRouter()

@employee_router.get("/employees")
async def read_employees(db : AsyncSession = Depends(as_session)):
    return await read_employees_service(db)

@employee_router.get("/permissions")
async def read_permissions():
    async with get_session() as session:
        session.begin()
        data = (await session.execute(select(Permission))).scalars().all()
        
        perms = [{"code":perm.code, "description": perm.description, "resource": perm.resource, "timestamp":perm.created_at} for perm in data]
        return perms

@employee_router.post("/login")
async def login_employee(login : Login, db : AsyncSession = Depends(as_session)):
    
    try:
        id = await login_employee_service(login, db)
        return {"detail": f"Successful Login as {id}"}
    except DomainException:
        raise HTTPException(status_code=401, detail="Invalid Credentials")

@employee_router.post("/create")
async def create_employee(employee : CreateEmployee, db : AsyncSession = Depends(as_session)):
    
    try:
        await create_employee_service(employee, db)
        return "Created"
    except DomainException:
        raise HTTPException(status_code=401, detail="Incorrect Entries")
    
@employee_router.post("/delete")
async def delete_employee(employee : FindEmployee, db : AsyncSession = Depends(as_session), header : str = Header(None)):
    
    print(header, employee.id)
    try:
        await delete_employee_service(employee, db, header)
        return f"Successfully Deleted {employee.id}"
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))