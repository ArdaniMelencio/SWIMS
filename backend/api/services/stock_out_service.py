import json

from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.inventory_service import InventoryService
from backend.db.models          import StockOut
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class StockOutService(BaseService[StockOut]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockOut, session)

    async def create_stockout(self, payload, authorization):
        inventory_service = InventoryService(self.session)
        payload["inventory"] = await inventory_service.get(payload.get("inventory_id"))
        payload["inventory"].system_count -= payload.get("quantity_out") or 0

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