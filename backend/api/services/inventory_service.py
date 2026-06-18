import datetime
from typing import Sequence
from sqlalchemy import  and_, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends
from backend.core.exceptions    import NoRecords, RecordException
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
        
    async def get_days_stock_in(self, payload : dict):
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total")).where(and_(
                    StockIn.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                        StockIn.inventory_id == payload.get("inventory_id"))
                            ).limit(1)
                
            return (await self.session.execute(statement)).scalar_one_or_none()
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_days_stock_out(self, payload : dict):
        
        try:
            statement = select(func.sum(
                StockOut.quantity_out).label("Total")).where(and_(
                    StockOut.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                         StockOut.inventory_id == payload.get("inventory_id"))
                            ).limit(1)
                
            return (await self.session.execute(statement)).scalar_one_or_none()
            
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException
        
    async def get_previous_data_days(self, inventory_id : str):
        try:
            stock_in = select(func.sum(
                StockIn.quantity_received).label("Total")
                ).where(
                    and_(
                        StockIn.created_at < (datetime.datetime.now()-datetime.timedelta(days=8)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockIn.inventory_id == inventory_id
                            ).limit(1)
            stock_in = (await self.session.execute(stock_in)).scalar_one_or_none()
                
            stock_out = select(func.sum(
                StockOut.quantity_out).label("Total")
                ).where(
                    and_(
                        StockOut.created_at < (datetime.datetime.now()-datetime.timedelta(days=8)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockOut.inventory_id == inventory_id
                            ).limit(1)
            stock_out = (await self.session.execute(stock_out)).scalar_one_or_none()
                
            return ((stock_in or 0) - (stock_out or 0)) 
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException
    
    async def get_stock_count_daily(self, inventory_id : str):
        
        previous_data = (await self.get_previous_data_days(inventory_id))
        
        try:
            
            stock_in = []
            stock_out = []
            for i in range(1, 8):
                stock_in.append(await self.get_days_stock_in({"days":i, "inventory_id":inventory_id}))
                stock_out.append(await self.get_days_stock_out({"days":i, "inventory_id":inventory_id}))

            
            stock_count = []
            for i, item in enumerate(stock_in):

                stockin = item if item != None else 0
                stocks= stock_out[i] if stock_out[i] != None else 0

                stock_count.append(previous_data + stockin - stocks)

            return {"name":inventory_id, "stock_count_daily":stock_count}
                
        except:
            raise
        
    async def get_weeks_stock_in(self, payload : dict):
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total")).where(and_(
                    StockIn.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(weeks=payload.get("weeks") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                        StockIn.inventory_id == payload.get("inventory_id"))
                            ).limit(1)
                
            return (await self.session.execute(statement)).scalar_one_or_none()
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_weeks_stock_out(self, payload : dict):
        
        try:
            statement = select(func.sum(
                StockOut.quantity_out).label("Total")).where(and_(
                    StockOut.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(weeks=payload.get("weeks") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                         StockOut.inventory_id == payload.get("inventory_id"))
                            ).limit(1)
                
            return (await self.session.execute(statement)).scalar_one_or_none()
            
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_previous_data_weeks(self, inventory_id : str):
        try:
            stock_in = select(func.sum(
                StockIn.quantity_received).label("Total")
                ).where(
                    and_(
                        StockIn.created_at < (datetime.datetime.now()-datetime.timedelta(weeks=5)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockIn.inventory_id == inventory_id
                            ).limit(1)
            stock_in = (await self.session.execute(stock_in)).scalar_one_or_none()
                
            stock_out = select(func.sum(
                StockOut.quantity_out).label("Total")
                ).where(
                    and_(
                        StockOut.created_at < (datetime.datetime.now()-datetime.timedelta(weeks=5)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockOut.inventory_id == inventory_id
                            ).limit(1)
            stock_out = (await self.session.execute(stock_out)).scalar_one_or_none()
                
            return ((stock_in or 0) - (stock_out or 0)) 
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_stock_count_weekly(self, inventory_id : str):
        
        previous_data = (await self.get_previous_data_days(inventory_id))
        
        try:
            
            stock_in = []
            stock_out = []
            for i in range(1, 5):
                stock_in.append(await self.get_weeks_stock_in({"weeks":i, "inventory_id":inventory_id}))
                stock_out.append(await self.get_weeks_stock_out({"weeks":i, "inventory_id":inventory_id}))

            stock_count = []
            for i, item in enumerate(stock_in):

                stockin = item if item != None else 0
                stocks= stock_out[i] if stock_out[i] != None else 0

                stock_count.append(previous_data + stockin - stocks)

            return {"name":inventory_id, "stock_count_weekly":stock_count}
                
        except:
            raise

    async def get_all_products(self):
        try:
            statement = select(Product.name, 
                               Product.sku, 
                               func.sum(StockIn.quantity_received).label("stock_in"),
                               func.sum(StockPull.quantity_pulled).label("stock_pull"),
                               func.sum(StockOut.quantity_out).label("stock_out"),
                               (func.sum(StockIn.quantity_received)-func.sum(StockOut.quantity_out)).label("stock_count")
                ).select_from(Product).join_from(
                    Product, StockIn, Product.sku == StockIn.inventory_id
                ).join_from(
                    Product, StockPull, Product.sku == StockPull.inventory_id
                ).join_from(
                    Product, StockOut, Product.sku == StockOut.inventory_id
                ).group_by(Product.sku).order_by(Product.sku.desc())

            result = await self.session.execute(statement)
            data_list = []
            
            for row in result:
                data_list.append({
                    "product_name":row[0],
                    "inventory_id":row[1],
                    "stock_in":row[2],
                    "stock_pull":row[3],
                    "stock_out":row[4],
                    "stock_count":row[5]
                })
                
            return data_list 

        except Exception as e:
            LOG.critical(e)
            raise RecordException