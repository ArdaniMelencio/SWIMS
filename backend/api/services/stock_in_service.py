import json

from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services import acknowledgement_service
from backend.api.services.acknowledgement_service import AcknowledgementService
from backend.api.services.audit_service import AuditLogService
from backend.api.services.employee_services import EmployeeService
from backend.api.services.inventory_service import InventoryService
from backend.db.models          import Acknowledgement, Employee, Inventory, StockIn
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class StockInService(BaseService[StockIn]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockIn, session)

    async def create_stockin(self, payload : dict, authorization):
        
        acknowledgement_service = AcknowledgementService(self.session)
        inventory_service = InventoryService(self.session)
        acknowledgement_dict = {
            "employee_id":authorization.get("emp_id"),
            "warehouse_id":1
        }
        
        result = await acknowledgement_service.create(acknowledgement_dict)
        inventory = await inventory_service.get(payload.get("inventory_id")) or  Inventory
        inventory.system_count += payload.get("quantity_received") or 0
        
        payload["acknowledgement_id"] = result.id
        payload["acknowledgement"] = result
        payload["inventory"] = inventory
                
        stockin = await super().create(payload)
        
        audit = AuditLogService(self.session)
        await audit.create({
            "event_type":"create",
            "employee_id": authorization.get("emp_id"),
            "resource_type":"inventory",
            "target_table":"stock_in",
            "target_id":stockin.id,
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        
        return stockin
    