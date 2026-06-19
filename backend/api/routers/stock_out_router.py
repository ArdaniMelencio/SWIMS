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
    InventoryStockLow,
    NoRecords,
    RecordCreateError,
    RecordExists,
    RecordNotFound,
    RecordUpdateError )
from backend.core.token import PermissionChecker
from backend.core.hashing import get_hashed
from backend.api.services import *
from shared.log_handler import LOG
from shared.schemas import CreateStockOut, GetInventoryID


stock_out_router = APIRouter(prefix="/stockout", tags=["inventory:stockout"])
"""Router for all role-related endpoints."""

@stock_out_router.post("/create")
async def create_stockout(payload : CreateStockOut, service : StockOutService = Depends(), authorization = Depends(PermissionChecker("inventory.transaction.out"))):
    try:
        result = await service.create_stockout(payload.model_dump(), authorization)
        return result
    except InventoryStockLow as e:
        LOG.critical(e)
        raise HTTPException(status_code=403, detail="Inventory stock is too low")
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@stock_out_router.get("/read") #wrong
async def read_roles(service : StockOutService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))) -> Sequence[dict]:
    try:
        return await service.read_stockout()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@stock_out_router.get("/get_weekly")
async def get_weekly(service : StockOutService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_weekly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")
    
@stock_out_router.get("/get_monthly")
async def get_monthly(service : StockOutService = Depends(), authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.get_monthly()
    except Exception as e:
        raise HTTPException(status_code=500, detail="internal error")
    
@stock_out_router.post("/get_day")
async def get_day(
    payload : GetInventoryID, 
    service : StockOutService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_week(payload.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error")