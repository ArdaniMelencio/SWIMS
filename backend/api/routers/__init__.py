from fastapi import APIRouter

from backend.api.routers.auth_router import auth_router
from backend.api.routers.employee_router import employee_router
from backend.api.routers.routers import warehouse_router 

system_router = APIRouter(prefix="/system", tags=["system"])
"""Router for all service-related endpoints."""

__all__ = ["auth_router", "employee_router", "warehouse_router", "system_router"]