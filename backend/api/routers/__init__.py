"""
Employee Router

Handles employee CRUD operations. 

Endpoints
---------
POST   /create
GET    /read
POST   /update
POST   /delete
"""

from fastapi import APIRouter

from backend.api.routers.product_router import product_router
from backend.api.routers.auth_router import auth_router
from backend.api.routers.employee_router import employee_router
from backend.api.routers.warehouse_router import warehouse_router 
from backend.api.routers.role_router import role_router
from backend.api.routers.product_router import product_router
from backend.api.routers.inventory_router import inventory_router
from backend.api.routers.stock_in_router import stock_in_router
from backend.api.routers.stock_out_router import stock_out_router
from backend.api.routers.stock_pull_router import stock_pull_router
from backend.api.routers.rts_router import rts_router

system_router = APIRouter(prefix="/system", tags=["system"])
"""Router for all endpoints."""

__all__ = [
    "auth_router", "employee_router", "warehouse_router",
    "system_router", "role_router", "product_router", 
    "inventory_router", "stock_in_router", "stock_out_router", 
    "stock_pull_router", "rts_router"]


# Inventory gets created with product *should be changed when multiple warehouses
# stock in increases inventory
# stock pull decrease
# stock out does not decreases, only compare 