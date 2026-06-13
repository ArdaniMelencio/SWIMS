from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.db.models          import Role, RolePermission
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from backend.core.exceptions import RecordExists, RecordCreateError

class RoleService(BaseService[Role]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Role, session)
    
    async def view(self):
        
        print(self.model())
        pass
    
    async def _add_role_permissions(self, payload : dict):
        
        for permission in payload["permission_codes"]:
            self.session.add(RolePermission(role_id=self.model.id, permission_code=permission))
        
    
    ## create should create role at first, then create linking roleperms aligning with the present permission codes via (payload["permissions"] as list)
    async def create_role(self, payload : dict):
        
        try:
            if payload.get("id"):
                if await self.get(payload["id"]):
                    raise RecordExists(self.model, payload["id"])
            
            obj = self.model(**payload)
            
            await self._add_role_permissions(payload)
            
            self.session.add(obj)
            await self.session.flush()
            await self.session.commit()
            return obj
        except IntegrityError:
            await self.session.rollback()
            raise RecordCreateError
        
    # delete should check for any account using roleid