from sqlalchemy import select
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.db.models          import Inventory, Product
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class InventoryService(BaseService[Inventory]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Inventory, session)

        async def remaining_stock(self):

            result = await self.session.execute(
                select(
                    Product.name,
                    Inventory.system_count
                )
                .join(
                    Inventory,
                    Product.sku == Inventory.sku
                )
                .order_by(
                    Inventory.system_count.desc()
                )
                .limit(1)
            )

            row = result.first()

            if row is None:
                return {
                    "product": "N/A",
                    "qty": 0
                }

            return {
                "product": row.name,
                "qty": row.system_count
            }