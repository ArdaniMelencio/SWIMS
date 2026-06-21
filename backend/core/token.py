import json
import jwt

from datetime           import datetime, timedelta, timezone
from typing             import Any, Dict
from uuid               import uuid4

from fastapi.security   import HTTPBearer, HTTPAuthorizationCredentials
from jwt.exceptions import ExpiredSignatureError
from redis.asyncio      import ConnectionPool, Redis
from fastapi            import Depends, HTTPException

from shared.log_handler import LOG

SECRET_KEY = "SWIMS_DATABASE_298328_SECRET_KEY"
ALGORITHM = "HS256"

# Token Expiration Constants
ACCESS_TOKEN_EXPIRE_MINUTES = 30       # Value in minutes
REFRESH_TOKEN_EXPIRE_HOURS  = 60*8     # 8 Hours for whole-day validity
REDIS_BUFFER                = 3

bearer_scheme = HTTPBearer()
CONNECTION_POOL = ConnectionPool(host="localhost", port=6379, db=0, decode_responses=True)

class PermissionChecker:
    """
    Depends class for employee permission
    
    Attributes
    ----------
     - permission -- required permission
    
    Returns
    -------
     - payload
         - contains authorization bearer
    """
    def __init__(self, permission : str) -> None:
        self.permission = permission
    
    async def __call__(self, credentials : HTTPAuthorizationCredentials = Depends(bearer_scheme)) -> Dict:
        
        payload = await decode_token(credentials.credentials)
        async with Redis(connection_pool=CONNECTION_POOL, protocol=2) as r:
            
            key = f"employee:{payload['jti']}"
            
            if not await r.exists(key):
                raise HTTPException(status_code=403, detail="Employee session does not exist")    
            
            employee = await r.hgetall(key)  # type: ignore[misc] Ignores bug thinking hgetall is not async
        
        permissions = json.loads(employee.get("perms") or '{"None":"None"}')
        
        if not self.permission in permissions.keys():
            raise HTTPException(status_code=403, detail="Employee doesn't have required permission")
        
        return payload


async def create_token(data : dict, access_type : str) -> str:
    """Generates JWT token with expiry based on access_type
    
    Parameters
    ----------
     - data : dict -- auth header to place into token
     - access_type : str -- access or refresh
     
    Returns
    -------
     - str -- jwt encoded payload using key and algorithm
    """
    
    expire = datetime.now() + timedelta(
        minutes= ACCESS_TOKEN_EXPIRE_MINUTES
                if access_type == "access"
                else REFRESH_TOKEN_EXPIRE_HOURS
        )

    to_encode = data.copy()
    to_encode.update({"type":access_type, "exp":int(expire.timestamp())})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def decode_token(token: str) -> dict[str, Any]:
    """Decodes token into payload using key and algorithm"""
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except:
        raise HTTPException(status_code=511, detail="Expired Signature")

async def new_jti() -> str:
    """Produces a unique UUID4 and returns as string"""
    return str(uuid4())


async def store_session(payload : dict, permissions : dict):
    """Stores header details into redis via jti
    
    Parameters
    ----------
     - jti : str -- unique key for each employee session
     - emp_id : str -- session employee id
     - permissions : dict -- all available permissions
    """
    jti = payload["jti"]
    emp_id = payload["emp_id"]
    
    async with Redis(connection_pool=CONNECTION_POOL, protocol=2) as r:
        await r.hset(f"employee:{jti}", mapping={"emp_id":emp_id,"perms":json.dumps(permissions)})  # type: ignore[misc] Ignores bug thinking hset is not async
        await refresh_session(jti)

async def drop_session(jti : str):
    
    async with Redis(connection_pool=CONNECTION_POOL, protocol=2) as r:
        await r.delete(f"employee:{jti}")
        
async def refresh_session(jti : str):
    
    async with Redis(connection_pool=CONNECTION_POOL, protocol=2) as r:
        await r.expire(f"employee:{jti}",  int((datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES+REDIS_BUFFER)).timestamp() - int(datetime.now(tz=timezone.utc).timestamp())))