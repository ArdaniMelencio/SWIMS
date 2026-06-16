from typing import Any, Optional, Sequence
from fastapi import (
    HTTPException,
    APIRouter, 
    Depends
    )

from shared.schemas import CreateEmployee, DeleteEmployee, UpdateEmployee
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


role_router = APIRouter(prefix="/role", tags=["system:role"])
"""Router for all role-related endpoints."""

@role_router.post("/create")
async def create_role(payload, service : RoleService = Depends(), authorization = Depends(PermissionChecker("system.role.create"))):
    try:
        await service.create_role(payload.model_dump())
        return {"details":"role created successfully"}
    except:
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@role_router.get("/read")
async def read_roles(service : RoleService = Depends(), authorization = Depends(PermissionChecker("system.role.read"))) -> Sequence:
    try:
        return await service.list_range()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))