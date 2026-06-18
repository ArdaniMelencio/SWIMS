import json
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.customer_service import CustomerService
from backend.api.services.order_service import OrderService
from backend.db.models          import ReturnToSeller
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG
from shared.schemas.rts_schema import CreateRTS

class RTSService(BaseService[ReturnToSeller]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(ReturnToSeller, session)
        
    async def records(self, payload : CreateRTS, auth : dict):
        
        customer_service = CustomerService(self.session)
        order_service = OrderService(self.session)
        
        customer = await customer_service.create(payload.customer.model_dump())
        order = await order_service.get(payload.order.waybill) or \
                await order_service.create(payload.order.model_dump())
        
        rts : dict = payload.rts.model_dump()
        rts["customer_id"] = customer.id
        rts["order_id"] = order.id
        
        result = await super().create(rts)
        LOG.debug(f"[RTS] Created RTS id={result.id}")

        audit = AuditLogService(self.session)
        audit_entry = await audit.create({
            "event_type":"create",
            "employee_id": auth.get("emp_id"),
            "resource_type":"rts",
            "target_table":"return_to_seller",
            "target_id": str(result.id),
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        LOG.debug(f"[RTS] Audit log written id={audit_entry.id}, target_id={audit_entry.target_id}")

        return result