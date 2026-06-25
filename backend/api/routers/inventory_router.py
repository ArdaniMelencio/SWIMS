from typing import Dict, List, Sequence

from fastapi import APIRouter, Depends, HTTPException

from backend.api.services.inventory_management_service import InventoryManagementService
from backend.core.exceptions import NoRecords
from backend.core.token import PermissionChecker
from backend.api.services import *

from shared.log_handler import LOG
from shared.schemas import GetInventoryID, ReadInventory

inventory_router = APIRouter(prefix="/inventory", tags=["inventory"])
"""Router for all inventory-related endpoints."""

@inventory_router.get("/read", response_model=List[ReadInventory])
async def read_inventory(
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.product.read"))) -> Sequence[ReadInventory]:
    """
    Endpoint for reading inventory list
        
    Returns
    -------
     - List 
         - returns array of Inventory dicts
        
    Raises
    ------
     - HTTPException
         - 404 -- No inventory records found
    """    
    
    try:
        return await service.list_range()
    except NoRecords:
        raise HTTPException(
            status_code=404,
            detail="No inventory records found"
        )

@inventory_router.get("/lowest_stock")
async def lowest_stock(
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))) -> Dict:
    """
    Endpoint for getting lowest inventory stock
        
    Returns
    -------
     - Dict 
         - returns dict of lowest stock
        
    Raises
    ------
     - HTTPException
         - 404 -- No low stock record found
    """  
    try:
        return await service.lowest_stock()
    except NoRecords as e:
        LOG.warning(f"Products Record: {e}")
        raise HTTPException(
            status_code=404,
            detail="No low stock record found"
        )
        
@inventory_router.get("/audit")
async def audit_logs(
    service: AuditLogService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))) -> List[Dict]:
    """
    Endpoint for getting audit logs
        
    Returns
    -------
     - dict
         - status code and details
        
    Raises
    ------
     - HTTPException
         - 405 -- Failed create attempt
         - 406 -- Incorrect entries
    """
    try:
        return await service.get_full_audit_logs()
    except NoRecords:
        raise HTTPException(
            status_code=404,
            detail="No audit logs found"
        )
        
@inventory_router.get("/stock_movement")
async def get_stock_movement(
    service: InventoryManagementService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    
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
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    
    try:
        return await service.get_stock_count_daily(payload.model_dump()["inventory_id"])
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
            detail="Something went wrong :C"
        )
    
@inventory_router.post("/get_weekly")
async def get_weekly(
    payload : GetInventoryID,
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    
    try:
        return await service.get_stock_count_weekly(payload.model_dump()["inventory_id"])
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
            detail="Something went wrong :C"
        )
      
@inventory_router.post("/get_monthly")
async def get_monthly(
    payload : GetInventoryID,
    service: InventoryService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    
    try:
        return await service.get_stock_count_monthly(payload.model_dump()["inventory_id"])
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
            detail="Something went wrong :C"
        )

@inventory_router.get("/product_inventory")
async def get_all_products(
    service : InventoryManagementService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    
    try:
        return await service.get_all_products()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500,
            detail="Something went wrong :C"
        )
    

@inventory_router.get("/get_inventory_id")
async def get_inventory_id(
    service : InventoryManagementService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):

    try:
        return await service.get_inventory_id()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(
            status_code=500
        )