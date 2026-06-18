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
from shared.schemas.inventory_schema import CreateStockPull


stock_pull_router = APIRouter(prefix="/stockpull", tags=["inventory:stockpull"])
"""Router for all role-related endpoints."""

@stock_pull_router.post("/create")
async def create_role(payload : CreateStockPull, service : StockPullService = Depends(), authorization = Depends(PermissionChecker("inventory.transaction.out"))):
    try:
        result = await service.create_stockpull(payload.model_dump(), authorization)
        return result
    except:
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@stock_pull_router.get("/dashboard")
async def dashboard_stockpulls(
    service: StockPullService = Depends()
):
    try:
        return await service.top_stock_pulls()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@stock_pull_router.get("/get_weekly")
async def get_weekly(service : StockPullService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_weekly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")
    
@stock_pull_router.get("/get_monthly")
async def get_monthly(service : StockPullService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_monthly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")