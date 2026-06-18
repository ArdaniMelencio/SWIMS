from typing import Sequence
from fastapi import APIRouter, Depends, HTTPException

from backend.core.token import PermissionChecker
from backend.api.services import RTSService
from shared.schemas.rts_schema import CreateRTS

rts_router = APIRouter(prefix="/rts", tags=["rts"])

@rts_router.get("/daily")
async def daily_rts(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.summary.display"))
):
    try:
        return await service.daily()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@rts_router.get("/weekly")
async def weekly_rts(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.summary.display"))
):
    try:
        return await service.weekly()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@rts_router.get("/monthly")
async def monthly_rts(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.summary.display"))
):
    try:
        return await service.monthly()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@rts_router.get("/rts_rate")
async def rts_rate(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.summary.display"))
):
    try:
        return await service.rts_rate()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@rts_router.post("/record")
async def rts_records(
    payload : CreateRTS,
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.stocks.create"))
):
    try:
        return await service.records(payload, authorization)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@rts_router.patch("/status")
async def rts_status(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.stocks.update"))
):
    try:
        return await service.status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@rts_router.get("/view_report")
async def view_rts_report(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.summary.display"))
):
    try:
        return await service.report()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@rts_router.get("/generate_report")
async def generate_rts_report(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.summary.generate"))
):
    try:
        return await service.report()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))