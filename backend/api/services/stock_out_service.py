import datetime
import json
from typing import Any

from sqlalchemy import and_, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.inventory_service import InventoryService
from backend.api.services.stock_pull_service import StockPullService
from backend.core.exceptions import InventoryStockLow, RecordException, StockPullLow
from backend.db.models          import AuditLog, Product, StockOut
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class StockOutService(BaseService[StockOut]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockOut, session)

    async def create_stockout(self, payload, authorization):
        inventory_service = InventoryService(self.session)
        stock_pull_service = StockPullService(self.session)
        payload["inventory"] = await inventory_service.get(payload.get("inventory_id"))
        stock_pull = await stock_pull_service.get_all_of_key(payload.get("inventory_id")) or 0

        if (payload.get("quantity_out") or 0) > stock_pull - (await self.get_all_of_key(payload.get("inventory_id")) or 0):
            raise StockPullLow  
        
        payload["inventory"].system_count -= payload.get("quantity_out") or 0

        stockout = await super().create(payload)

        audit = AuditLogService(self.session)
        await audit.create({
            "event_type":"create",
            "employee_id": authorization.get("emp_id"),
            "resource_type":"inventory",
            "target_table":"stock_out",
            "target_id": str(stockout.id),
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
                
        return stockout
    
    async def read_stockout(self):
        
        try:
            subquery = select(AuditLog.employee_id).where(and_(
                AuditLog.target_id == StockOut.id,
                AuditLog.target_table == "stock_out"
            )).scalar_subquery()
            
            statement = select(Product.name, Product.sku, StockOut.quantity_out, subquery.label("emp_id")
                ).select_from(StockOut
                    ).where(StockOut.inventory_id == Product.id)
            result = (await self.session.execute(statement))
            data_list = []
            for row in result:
                data_list.append({
                    "product_name":row[0],
                    "inventory_id":row[1],
                    "quantity":row[2], 
                    "employee_id":row[3]                                                        
                })
            
            return data_list
        except IntegrityError:
            raise RecordException
    
    async def get_weekly(self):
        
        try:
            statement = select(func.sum(StockOut.quantity_out).label("Total"), Product.name).where(and_(
                    StockOut.created_at > (datetime.datetime.now()- datetime.timedelta(weeks=1)).replace(
                        hour=0, minute=0, second=0, microsecond=0),
                    Product.id == StockOut.inventory_id)).group_by(StockOut.inventory_id)
            result = (await self.session.execute(statement))
            data_list = []
            
            for row in result:
                data_dict = {
                    "quantity":row[0],
                    "product_id":row[1]
                }
                data_list.append(data_dict)
            
            return data_list
        except IntegrityError as e:
            raise RecordException
    
    async def get_monthly(self):
        
        try:
            statement = select(func.sum(StockOut.quantity_out).label("Total"), Product.name).where(and_(
                    StockOut.created_at > (datetime.datetime.now()- datetime.timedelta(weeks=4)).replace(
                        hour=0, minute=0, second=0, microsecond=0),
                    Product.id == StockOut.inventory_id)).group_by(StockOut.inventory_id)
            result = (await self.session.execute(statement))
            data_list = []
            
            for row in result:
                
                if row[1] != None:
                    data_list.append({
                        "quantity":row[0],
                        "product_id":row[1]
                    })
            
            return data_list
        except IntegrityError as e:
            raise RecordException
    
    async def get_day(self, payload : dict):
        
        try:
            statement = select(func.sum(
                StockOut.quantity_out).label("Total")).where(and_(
                    StockOut.created_at >=(
                        datetime.datetime.now()-datetime.timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                    StockOut.created_at < (datetime.datetime.now()-datetime.timedelta(days=(payload.get("days") or 0)-1)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                        StockOut.inventory_id == payload.get("inventory_id"))
                            ).group_by(StockOut.inventory_id)
                
            result = (await self.session.execute(statement)).scalars().all()
            
            return result
                
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_week(self, payload : dict):
        try:
            data_list = []
            
            for day in range(1, 7):
                data_list.append(await self.get_day({"days":day, "inventory_id":payload.get("inventory_id")}))
                
            return data_list
            
        except Exception as e:
            LOG.critical(e)
            raise RecordException
        
    async def get_all_of_key(self, primary_key : Any):
        try:
            statement = select(func.sum(StockOut.quantity_out)).where(StockOut.inventory_id == primary_key)

            return (await self.session.execute(statement)).scalar_one_or_none()
        except:
            raise