from typing import Optional

from fastapi import APIRouter, HTTPException, Depends

from backend.core.exceptions import RecordNotFound, InvalidCredentials, IncorrectToken
from backend.core.token import bearer_scheme, HTTPAuthorizationCredentials
from backend.api.services import EmployeeService

from shared.log_handler import LOG
from shared.schemas import Login

auth_router = APIRouter(prefix="/auth", tags=["system:employees:auth"])
"""Router for all employee authentication-related endpoints."""

@auth_router.post("/login")
async def login_employee(
    payload : Login, 
    service : EmployeeService = Depends()) -> dict:
    """
    Endpoint for employee log-in
    
    Parameters
    ----------
     - payload : Login
         - Incoming json payload to login
        
    Returns
    -------
     - Dict 
         - Contains access_token, refresh_token, and token_type
        
    Raises
    ------
     - HTTPException:
         - 404 -- no employee is found in the database
         - 401 -- login credential is invalid
    """    
    try:
        value = await service.login(payload)
        return value
    except RecordNotFound as e:
        LOG.warning(e)
        raise HTTPException(status_code=404, detail="Employee Not Found")
    except InvalidCredentials as e:
        LOG.critical(e)
        raise HTTPException(status_code=403, detail="Invalid Credentials")

@auth_router.post("/refresh")
async def refresh_token(
    payload : dict, 
    service : EmployeeService = Depends()) -> Optional[str]:
    """
    Endpoint for authentication refresh
    
    Parameters
    ----------
     - payload : str
         - refresh token string
    
    Returns
    -------
     - Optional[str]
         - Contains new access_token or None
    """
    try:
        return await service.refresh(payload["refresh_token"])
    except IncorrectToken as e:
        LOG.critical(e)
        raise HTTPException(status_code=400, detail="Invalid Refresh Token")
    
@auth_router.get("/logout")
async def logout_employee(
    service : EmployeeService = Depends(), 
    authorization : HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    """
    Endpoint for employee logout
    
    Terminates redis session of client
    """
    try:
        await service.logout(authorization)
        return {"detail":"successfully logged out"}
    except Exception as e:
        LOG.critical(e)
        raise HTTPException(status_code=403, detail="Failed to logout")
