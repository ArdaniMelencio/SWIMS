from backend.api.services.inventory_management_service import InventoryManagementService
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
from shared.log_handler import LOG
from shared.schemas import CreateInventory, ReadInventory, GetInventoryID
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
        
@inventory_router.get("/audit")
async def audit_logs(
    service: AuditLogService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_audits_by_order()
    except NoRecords:
        raise HTTPException(
            status_code=404,
            detail="No audit logs found"
        )
        
@inventory_router.get("/stock_movement")
async def get_stock_movement(
    service: InventoryManagementService = Depends(),
):
    try:
        return await service.get_stock_movement()
    except NoRecords:
        raise HTTPException(
            status_code=404,
            detail="No stock movements"
        )
        
@inventory_router.post("/get_daily")
async def get_daily(
    payload : GetInventoryID,
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_stock_count_daily(payload.model_dump()["inventory_id"])
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
        )
    
@inventory_router.post("/get_weekly")
async def get_weekly(
    payload : GetInventoryID,
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_stock_count_weekly(payload.model_dump()["inventory_id"])
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
        )
      
@inventory_router.post("/get_monthly")
async def get_monthly(
    payload : GetInventoryID,
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_stock_count_monthly(payload.model_dump()["inventory_id"])
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
        )

@inventory_router.get("/product_inventory")
async def get_all_products(
    service : InventoryManagementService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))
):
    try:
        return await service.get_all_products()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
            
        )