from typing import Any, Optional, Sequence
from fastapi import (
    HTTPException,
    APIRouter, 
    Depends
    )

from shared.log_handler import LOG
from shared.schemas import CreateEmployee, DeleteEmployee, UpdateEmployee
from backend.core.exceptions import ( 
    ActiveUserError,
    DomainException,
    NoRecords,
    RecordCreateError,
    RecordDeleteError,
    RecordExists,
    RecordNotFound,
    RecordUpdateError 
    )
from backend.core.token import PermissionChecker
from backend.core.hashing import get_hashed
from backend.api.services import *
from shared.schemas.product_schema import CreateProduct


product_router = APIRouter(prefix="/product", tags=["inventory:product"])
"""Router for all product-related endpoints."""

@product_router.post("/create")
async def create_product(payload : CreateProduct, service : ProductService = Depends(), authorization = Depends(PermissionChecker("inventory.product.create"))):
    try:
        result = await service.create_product(payload.model_dump(), authorization)
        LOG.debug(f"Created {result}")
        return {"details":result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"error: {e}")

@product_router.get("/read")
async def read_product(service : ProductService = Depends(), authorization = Depends(PermissionChecker("inventory.product.read"))) -> Sequence:
    try:
        return await service.list_range()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@product_router.post("/delete")
async def delete_product(payload, service: ProductService = Depends(), authorization = Depends(PermissionChecker("inventory.product.delete"))):
    
    try:
        return await service.delete(payload.get("id"))
    except RecordNotFound:
        raise HTTPException(status_code=404, detail="Record ID not found")
    except RecordDeleteError:
        raise HTTPException(status_code=403, detail="Failed to delete record")