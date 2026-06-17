import datetime
from typing import Sequence
from sqlalchemy import  and_, select
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends
from backend.core.exceptions    import NoRecords
from backend.db.models          import Inventory, Product
from sqlalchemy.orm import selectinload, state
from sqlalchemy.sql import or_

from backend.core.exceptions import NoRecords
from backend.db.models          import AuditLog, Inventory, Product, StockIn, StockOut, StockPull
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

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
        
    async def get_stock_movement(self):

        try:
            
            default_args = [AuditLog.employee_id, AuditLog.target_table, Product.name]
            
            stockins = select(StockIn.inventory_id, StockIn.quantity_received.label("quantity"), *default_args, StockIn.created_at).select_from(
                StockIn).join_from(
                StockIn, AuditLog, AuditLog.target_table == "stock_in"
            ).join_from(
                StockIn, Product, StockIn.inventory_id == Product.id
            )
            
            stockouts = select(StockOut.inventory_id, StockOut.quantity_out.label("quantity"), *default_args, StockOut.created_at).select_from(
                StockOut).join_from(
                StockOut, AuditLog, AuditLog.target_table == "stock_out"
            ).join_from(
                StockOut, Product, StockOut.inventory_id == Product.id
            )
            
            stockpulls = select(StockPull.inventory_id, StockPull.quantity_pulled.label("quantity"), *default_args, StockPull.created_at).select_from(
                StockPull).join_from(
                StockPull, AuditLog, AuditLog.target_table == "stock_pull"
            ).join_from(
                StockPull, Product, StockPull.inventory_id == Product.id
            )
            
            statement = stockins.union(stockouts, stockpulls)
            #statement = stockpulls.union(statement)
            
            result = (await self.session.execute(statement))
            data_list = []
            
            for row in result:
                
                
                row_dict = {
                    "sku":row[0],
                    "quantity":row[1],
                    "emp_id":row[2],
                    "type":row[3],
                    "product_name":row[4],
                    "created_at":row[5]
                }
                data_list.append(row_dict)
                
            return data_list
        except Exception as e:
            LOG.critical(e)
            raise NoRecords
        
    async def get_stock_count_daily(self, sku: str):
        
        pass
