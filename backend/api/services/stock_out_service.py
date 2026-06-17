import datetime
import json

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.inventory_service import InventoryService
from backend.core.exceptions import RecordException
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
            "target_table":"stock_out",
            "target_id":"None",
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
                
        return await super().create(payload)
    
    async def get_weekly(self):
        
        try:
            statement = select(func.sum(StockOut.quantity_out).label("Total"), StockOut.inventory_id).where(StockOut.created_at > (datetime.datetime.now()- datetime.timedelta(days=7))).group_by(StockOut.inventory_id)
            result = (await self.session.execute(statement))
            data_list = []
            
            for row in result:
                data_dict = {
                    "quantity":row[0],
                    "product_id":row[1]
                }
                data_list.append(data_dict)
            
            return data_list
        except IntegrityError as e:
            raise RecordException