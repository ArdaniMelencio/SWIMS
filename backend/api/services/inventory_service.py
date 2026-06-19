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
from shared.helpers import month_range
from shared.log_handler import LOG

class InventoryService(BaseService[Inventory]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Inventory, session)

    async def lowest_stock(self) -> dict: # change to min. cap
        stmt = (
            select(Inventory, 
                   select(Product.name).select_from(Inventory).where(Inventory.sku == Product.sku).scalar_subquery()   
                ).where(Inventory.system_count < 500 ).limit(1)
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
        

        
    async def get_days_stock_in(self, payload : dict):
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total")).where(and_(
                    StockIn.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                    StockIn.created_at < (
                        datetime.datetime.now()-datetime.timedelta(days=payload["days"]-1)).replace(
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
                    StockOut.created_at < (
                        datetime.datetime.now()-datetime.timedelta(days=payload["days"]-1)).replace(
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
                        StockIn.created_at < (datetime.datetime.now()-datetime.timedelta(days=7)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockIn.inventory_id == inventory_id
                            ).limit(1)
            stock_in = (await self.session.execute(stock_in)).scalar_one_or_none()
                
            stock_out = select(func.sum(
                StockOut.quantity_out).label("Total")
                ).where(
                    and_(
                        StockOut.created_at < (datetime.datetime.now()-datetime.timedelta(days=7)).replace(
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
            for i in range(7, 0, -1):
                stock_in.append(await self.get_days_stock_in({"days":i, "inventory_id":inventory_id}))
                stock_out.append(await self.get_days_stock_out({"days":i, "inventory_id":inventory_id}))

            
            stock_count = []
            for i, item in enumerate(stock_in):

                stockin = item if item != None else 0
                stocks= stock_out[i] if stock_out[i] != None else 0

                previous_data += stockin - stocks
                stock_count.append(previous_data)

            return {"name":inventory_id, "stock_count_daily":stock_count}
                
        except:
            raise
        
    async def get_weeks_stock_in(self, payload : dict):
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total")).where(and_(
                    StockIn.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                    StockIn.created_at < (
                        datetime.datetime.now()-datetime.timedelta(days=payload["days"]-7)).replace(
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
                        datetime.datetime.now()-datetime.timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                    StockOut.created_at < (
                        datetime.datetime.now()-datetime.timedelta(days=payload["days"]-7)).replace(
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
                        StockIn.created_at < (datetime.datetime.now()-datetime.timedelta(days=28)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockIn.inventory_id == inventory_id
                            ).limit(1)
            stock_in = (await self.session.execute(stock_in)).scalar_one_or_none()
                
            stock_out = select(func.sum(
                StockOut.quantity_out).label("Total")
                ).where(
                    and_(
                        StockOut.created_at < (datetime.datetime.now()-datetime.timedelta(days=28)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockOut.inventory_id == inventory_id
                            ).limit(1)
            stock_out = (await self.session.execute(stock_out)).scalar_one_or_none()
                
            return ((stock_in or 0) - (stock_out or 0)) 
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_stock_count_weekly(self, inventory_id : str):
        
        previous_data = (await self.get_previous_data_weeks(inventory_id))
        
        try:
            
            stock_in = []
            stock_out = []
            for i in range(28, 0, -7):
                stock_in.append(await self.get_weeks_stock_in({"days":i, "inventory_id":inventory_id}))
                stock_out.append(await self.get_weeks_stock_out({"days":i, "inventory_id":inventory_id}))

            stock_count = []
            for i, item in enumerate(stock_in):

                stockin = item if item != None else 0
                stocks= stock_out[i] if stock_out[i] != None else 0
                previous_data += stockin - stocks
                stock_count.append(previous_data)

            return {"name":inventory_id, "stock_count_weekly":stock_count}
                
        except:
            raise

    async def get_months_stock_in(self, payload : dict):
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total")).where(and_(
                    StockIn.created_at.between(payload["start"], payload["end"]),
                        StockIn.inventory_id == payload.get("inventory_id"))
                            ).limit(1)
                
            return (await self.session.execute(statement)).scalar_one_or_none()
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_months_stock_out(self, payload : dict):
        
        try:
            statement = select(func.sum(
                StockOut.quantity_out).label("Total")).where(and_(
                    StockOut.created_at.between(payload["start"], payload["end"]),
                         StockOut.inventory_id == payload.get("inventory_id"))
                            ).limit(1)
                
            return (await self.session.execute(statement)).scalar_one_or_none()
            
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_previous_data_months(self, inventory_id : str):
        try:
            stock_in = select(func.sum(
                StockIn.quantity_received).label("Total")
                ).where(
                    and_(
                        StockIn.created_at < (datetime.datetime.now()-datetime.timedelta(days=324)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockIn.inventory_id == inventory_id
                            ).limit(1)
            stock_in = (await self.session.execute(stock_in)).scalar_one_or_none()
                
            stock_out = select(func.sum(
                StockOut.quantity_out).label("Total")
                ).where(
                    and_(
                        StockOut.created_at < (datetime.datetime.now()-datetime.timedelta(days=324)).replace(
                            hour=0, minute=0, second=0, microsecond=0)),
                         StockOut.inventory_id == inventory_id
                            ).limit(1)
                
            stock_out = (await self.session.execute(stock_out)).scalar_one_or_none()
            result = ((stock_in or 0) - (stock_out or 0)) 
            print(result)
            return result
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_stock_count_monthly(self, inventory_id : str):
        
        previous_data = (await self.get_previous_data_months(inventory_id))
        
        try:
            
            stock_in = []
            stock_out = []
            for start, end in month_range():
                start = start.strftime('%Y-%m-%d')
                end = end.strftime('%Y-%m-%d')
                
                stock_in.append(await self.get_months_stock_in({"start":start, "end":end, "inventory_id":inventory_id}))
                stock_out.append(await self.get_months_stock_out({"start":start, "end":end, "inventory_id":inventory_id}))

            stock_count = []
            for i, item in enumerate(stock_in):

                stockin = item if item != None else 0
                stocks= stock_out[i] if stock_out[i] != None else 0

                previous_data += stockin - stocks
                stock_count.append(previous_data)

            return {"name":inventory_id, "stock_count_monthly":stock_count}
                
        except:
            raise

