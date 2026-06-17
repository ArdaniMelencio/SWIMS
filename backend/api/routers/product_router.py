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
    RecordUpdateError 
    )
from backend.core.token import PermissionChecker
from backend.core.hashing import get_hashed
from backend.api.services import *


product_router = APIRouter(prefix="/product", tags=["inventory:product"])
"""Router for all product-related endpoints."""

@product_router.post("/create")
async def create_product(payload, service : ProductService = Depends(), authorization = Depends(PermissionChecker("system.product.create"))):
    try:
        await service.create(payload.model_dump())
        return {"details":"product created successfully"}
    except:
        raise HTTPException(status_code=400, detail="Update pending on httpexceptions")

@product_router.get("/read")
async def read_product(service : ProductService = Depends(), authorization = Depends(PermissionChecker("system.product.read"))) -> Sequence:
    try:
        return await service.list_range()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@product_router.get("/remaining-stock")
async def remaining_stock(service: ProductService = Depends()):
    try: 
        return await service.remaining_stock()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))