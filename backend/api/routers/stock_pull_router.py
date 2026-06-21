from typing import Any, Dict, Optional, Sequence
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
from shared.schemas import CreateStockPull
from shared.log_handler import LOG

stock_pull_router = APIRouter(prefix="/stockpull", tags=["inventory:stockpull"])
"""Router for all role-related endpoints."""

@stock_pull_router.post("/create")
async def create_stockpull(payload : CreateStockPull, service : StockPullService = Depends(), authorization = Depends(PermissionChecker("inventory.transaction.out"))):
    try:
        result = await service.create_stockpull(payload.model_dump(), authorization)
        return result
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@stock_pull_router.get("/read")
async def read_stockpull(
    service : StockPullService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))) -> Sequence[Dict]:
    try:
        result = await service.read_stockpull()
        return result
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=500)
    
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