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
from shared.schemas import CreateInventory, ReadInventory
from fastapi import APIRouter, Depends, HTTPException


inventory_router = APIRouter(prefix="/inventory", tags=["inventory"])

@inventory_router.post("/create")
async def create_inventory(
    payload: CreateInventory,
    service: InventoryService = Depends()
):
    await service.create(payload.model_dump())

@inventory_router.get("/read")
async def read_inventory(
    service: InventoryService = Depends()
):
    try:
        return await service.list_range()
    except NoRecords:
        raise HTTPException(
            status_code=404,
            detail="No inventory records found"
        )

@inventory_router.get("/lowest_stock")
async def lowest_stock(
    service: InventoryService = Depends()
):
    return await service.lowest_stock()