import json

from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.inventory_service import InventoryService
from backend.db.models          import StockPull
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class StockPullService(BaseService[StockPull]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockPull, session)

    async def create_stockpull(self, payload : dict, authorization):
        
        inventory_service = InventoryService(self.session)
        payload["inventory"] = await inventory_service.get(payload.get("inventory_id"))
        
        audit = AuditLogService(self.session)
        await audit.create({
            "event_type":"create",
            "employee_id": authorization.get("emp_id"),
            "resource_type":"inventory",
            "target_table":"stock_pull",
            "target_id":"None",
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        
        return await super().create(payload)