from sqlalchemy import select
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.db.models          import Inventory, Product
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class InventoryService(BaseService[Inventory]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Inventory, session)
        
    async def transact(self, inventory : Inventory,  value : int, mode : str):
        
        self.model = inventory
        
        match (mode):
            case "in":
                self.model.system_count += value
            case "out":
                self.model.system_count -= value
                
        await self.update(self.model.id, {"system_count":self.model.system_count})