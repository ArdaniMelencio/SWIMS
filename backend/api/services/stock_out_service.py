from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.inventory_service import InventoryService
from backend.db.models          import StockOut
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class StockOutService(BaseService[StockOut]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockOut, session)

    async def create_stockout(self, payload):
        inventory_service = InventoryService(self.session)
        payload["inventory"] = await inventory_service.get(payload.get("inventory_id"))
        payload["inventory"].system_count -= payload.get("quantity_out") or 0
        
        return await super().create(payload)