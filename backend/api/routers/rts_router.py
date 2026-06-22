from typing import Sequence
from fastapi import APIRouter, Depends, HTTPException, status

from backend.core.token import PermissionChecker
from backend.api.services import RTSService
from shared.log_handler import LOG
from shared.schemas.rts_schema import CreateRTS, UpdateRTS

rts_router = APIRouter(prefix="/rts", tags=["rts"])
    
@rts_router.post("/record")
async def rts_records(
    payload : CreateRTS,
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.stocks.create"))):
    try:
        return await service.records(payload, authorization)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@rts_router.get("/view_records")
async def rts_status(
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.stocks.update"))
):
    try:
        return await service.view_records()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=500)

@rts_router.post("/status")
async def rts_status(
    payload: UpdateRTS,
    service: RTSService = Depends(),
    authorization=Depends(PermissionChecker("inventory.stocks.update"))):
    try:
        return await service.update_by_waybill(payload.order_id, payload.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@rts_router.get("/view_status")
async def view_status(
    service : RTSService = Depends(),
    authorization = Depends(PermissionChecker("inventory.stocks.read"))):
    try:
        return await service.view_status()
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=500)
