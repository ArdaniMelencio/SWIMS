import datetime
import json
from typing import Any, Dict, Sequence

from sqlalchemy.ext.asyncio     import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlalchemy                 import and_, func, select
from fastapi                    import Depends

from backend.api.services.audit_service import AuditLogService
from backend.api.services.inventory_service import InventoryService
from backend.api.services.stock_in_service import StockInService
from backend.core.exceptions import InventoryStockLow, RecordException
from backend.db.models          import AuditLog, StockIn, StockPull, Product
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class StockPullService(BaseService[StockPull]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockPull, session)

    async def create_stockpull(self, payload : dict, authorization):
        
        inventory_service = InventoryService(self.session)
        payload["inventory"] = await inventory_service.get(payload.get("inventory_id"))
        current_stock = (await self.get_all_stock_in_of_key(payload.get("inventory_id")) or 0)
        if payload.get("quantity_pulled", 0) > current_stock - (await self.get_all_of_key(payload.get("inventory_id")) or 0):
            raise InventoryStockLow
        stockpull = await super().create(payload)
        
        LOG.info(f"QP: {payload.get("quantity_pulled")}, QS")
        
        audit = AuditLogService(self.session)
        await audit.create({
            "event_type":"create",
            "employee_id": authorization.get("emp_id"),
            "resource_type":"inventory",
            "target_table":"stock_pull",
            "target_id": str(stockpull.id),
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        
        return stockpull
    
    async def read_stockpull(self) -> Sequence[Dict]:
        
        try:
            statement = select(
                select(Product.name).where(Product.id == StockPull.inventory_id).scalar_subquery().label("product_name"),
                StockPull.inventory_id,
                StockPull.quantity_pulled,
                select(
                    AuditLog.employee_id
                ).select_from(StockPull
                    ).where(and_(
                        AuditLog.target_table == "stock_pull",
                        AuditLog.target_id == StockPull.id
                    )).scalar_subquery()
            ).order_by(StockPull.created_at.desc())
            result = await self.session.execute(statement)
            data_list = []
            for row in result:
                if row[0] != None:
                    data_list.append({
                        "product_name":row[0],
                        "inventory_id":row[1],
                        "quantity_pulled":row[2],
                        "employee_id":row[3]
                    })
                
            return data_list
            
        except IntegrityError:
            raise RecordException
    
    async def get_weekly(self):
        
        try:
            statement = select(func.sum(StockPull.quantity_pulled).label("Total"), Product.name).where(and_(
                    StockPull.created_at > (datetime.datetime.now()- datetime.timedelta(weeks=1)).replace(
                        hour=0, minute=0, second=0, microsecond=0),
                    Product.id == StockPull.inventory_id)).group_by(StockPull.inventory_id)
            result = (await self.session.execute(statement))
            data_list = []
            
            for row in result:
                if row[1] != None:
                    data_list.append({
                        "quantity":row[0],
                        "product_name":row[1]
                    })
            
            return data_list
        except IntegrityError as e:
            raise RecordException
        
    async def get_monthly(self):
        
        try:
            statement = select(func.sum(StockPull.quantity_pulled).label("Total"), Product.name).where(and_(
                    StockPull.created_at > (datetime.datetime.now()- datetime.timedelta(weeks=4)).replace(
                        hour=0, minute=0, second=0, microsecond=0),
                    Product.id == StockPull.inventory_id)).group_by(StockPull.inventory_id)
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
        
    async def top_stock_pulls(self):
        try:
            statement = (
                select(
                    Product.name,
                    StockPull.quantity_pulled
                )
                .join(
                    Product,
                    StockPull.inventory_id == Product.sku
                )
                .order_by(
                    StockPull.quantity_pulled.desc()
                )
                .limit(4)
            )

            result = await self.session.execute(statement)

            
            
            data_list = []
            for row in result:
                if row.name != None:
                    data_list.append({
                        "name": row.name,
                        "quantity":row.quantity_pulled
                    })
                    
            return data_list

        except IntegrityError as e:
            raise RecordException
        
    async def get_all_of_key(self, primary_key : Any):
        try:
            statement = select(func.sum(StockPull.quantity_pulled)).where(StockPull.inventory_id == primary_key)

            return (await self.session.execute(statement)).scalar_one_or_none()
        except:
            raise

    async def get_all_stock_in_of_key(self, primary_key : Any):
        try:
            statement = select(func.sum(StockIn.quantity_received)).where(StockIn.inventory_id == primary_key)

            return (await self.session.execute(statement)).scalar_one_or_none()
        except:
            raise
