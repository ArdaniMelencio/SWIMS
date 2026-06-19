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
from shared.log_handler import LOG
from shared.schemas import CreateStockIn, GetInventoryID


stock_in_router = APIRouter(prefix="/stockin", tags=["inventory:stockin"])
"""Router for all role-related endpoints."""

@stock_in_router.post("/create")
async def create_stockin(payload : CreateStockIn, service : StockInService = Depends(), authorization = Depends(PermissionChecker("inventory.transaction.in"))):
    try:
        result = await service.create_stockin(payload.model_dump(), authorization)
        return result
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@stock_in_router.get("/read")
async def read_stockin(service : StockInService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))) -> Sequence:
    try:
        return await service.read_stockin()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=500, detail=str(e))
    
@stock_in_router.get("/get_weekly")
async def get_weekly(service : StockInService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_weekly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")
    
@stock_in_router.get("/get_monthly")
async def get_monthly(service : StockInService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_monthly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")
    
@stock_in_router.post("/get_day")
async def get_day(
    payload : GetInventoryID, 
    service : StockInService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_week(payload.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error")