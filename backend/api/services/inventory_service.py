from sqlalchemy import select
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends
from backend.core.exceptions    import NoRecords
from backend.db.models          import Inventory, Product
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class InventoryService(BaseService[Inventory]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Inventory, session)

    async def lowest_stock(self):
        stmt = (
            select(Inventory, Product.name)
            .join(Product, Product.sku == Inventory.sku)
            .order_by(Inventory.system_count.asc())
            .limit(1)
        )

        result = await self.session.execute(stmt)
        row = result.first()

        if not row:
            raise NoRecords()

        inventory, product_name = row

        return {
            "sku": inventory.sku,
            "name": product_name,
            "system_count": inventory.system_count,
            "warehouse_id": inventory.warehouse_id
        }