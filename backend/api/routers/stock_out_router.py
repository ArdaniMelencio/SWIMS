import json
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
from shared.schemas.inventory_schema import CreateStockOut, GetDays


stock_out_router = APIRouter(prefix="/stockout", tags=["inventory:stockout"])
"""Router for all role-related endpoints."""

@stock_out_router.post("/create")
async def create_role(payload : CreateStockOut, service : StockOutService = Depends(), authorization = Depends(PermissionChecker("inventory.transaction.out"))):
    try:
        result = await service.create_stockout(payload.model_dump(), authorization)
        return result
    except:
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@stock_out_router.get("/read") #wrong
async def read_roles(service : RoleService = Depends(), authorization = Depends(PermissionChecker("system.role.read"))) -> Sequence:
    try:
        return await service.list_range()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@stock_out_router.get("/get_weekly")
async def get_weekly(service : StockOutService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_weekly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")
    
@stock_out_router.post("/get_day")
async def get_day(
    payload : GetDays, 
    service : StockOutService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_week(payload.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error")