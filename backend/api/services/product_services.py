import json

from sqlalchemy import select
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.inventory_service import InventoryService
from backend.api.services.warehouse_services import WarehouseService
from backend.core.exceptions import RecordCreateError
from backend.db.models          import Product
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class ProductService(BaseService[Product]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Product, session)

    async def create_product(self, payload : dict, auth):
        
        result = await super().create(payload)
        
        inventory_service = InventoryService(self.session)
        
        inventory_service.model.warehouse = await WarehouseService(self.session).get(1)
        inventory_service.model.product = self.model()
        
        try:
            await inventory_service.create({
            "sku":payload.get("id"),
            "warehouse_id":1,
            "system_count":0
            })
        except Exception:
            return "failed"
            
        LOG.debug(f"Created {inventory_service.model()}")
        
        audit = AuditLogService(self.session)
        await audit.create({
            "event_type":"create",
            "employee_id": auth.get("emp_id"),
            "resource_type":"product",
            "target_table":"product",
            "target_id":result.id,
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        
        return result
    
    async def get_all_product_sku(self):
        try:
            statement = select(Product.sku)
            return (await self.session.execute(statement)).scalars().all()

        except:
            raise