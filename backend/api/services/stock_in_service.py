from datetime import timedelta
import datetime
import json

from sqlalchemy import String, and_, cast, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.api.services import acknowledgement_service
from backend.api.services.acknowledgement_service import AcknowledgementService
from backend.api.services.audit_service import AuditLogService
from backend.api.services.employee_services import EmployeeService
from backend.api.services.inventory_service import InventoryService
from backend.core.exceptions import RecordException
from backend.db.models          import Inventory, Product, StockIn, AuditLog
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class StockInService(BaseService[StockIn]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(StockIn, session)

    async def create_stockin(self, payload : dict, authorization):
        
        acknowledgement_service = AcknowledgementService(self.session)
        inventory_service = InventoryService(self.session)
        
        result = await acknowledgement_service.create({
            "employee_id":authorization.get("emp_id"),
            "warehouse_id":1,
            "supplier_id":1})
        
        inventory = await inventory_service.get(payload.get("inventory_id")) or  Inventory
        inventory.system_count += payload.get("quantity_received") or 0
        
        payload["acknowledgement_id"] = result.id
        payload["acknowledgement"] = result
        payload["inventory"] = inventory
                
        stockin = await super().create(payload)
        
        audit = AuditLogService(self.session)
        await audit.create({
            "event_type":"create",
            "employee_id": authorization.get("emp_id"),
            "resource_type":"inventory",
            "target_table":"stock_in",
            "target_id": str(stockin.id),
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        
        return stockin
    
    # async def read_stockin(self):
        
    #     try:
    #         subquery = select(AuditLog.employee_id).where(and_(
    #             AuditLog.target_id == StockIn.id,
    #             AuditLog.target_table == "stock_in"
    #         )).scalar_subquery()
            
    #         statement = select(Product.name, Product.sku, StockIn.quantity_received, subquery.label("emp_id")
    #             ).select_from(StockIn
    #                 ).where(StockIn.inventory_id == Product.id)
    #         result = (await self.session.execute(statement))
    #         data_list = []
    #         for row in result:
    #             data_list.append({
    #                 "product_name":row[0],
    #                 "inventory_id":row[1],
    #                 "quantity_in":row[2], 
    #                 "employee_id":row[3],                                                        
    #                 "created_at":str(row[4])                                                        
    #             })
            
    #         return data_list
    #     except IntegrityError:
    #         raise RecordException
    
    async def read_stockin(self):
        try:
            emp_subquery = select(AuditLog.employee_id).where(
                and_(
                    AuditLog.target_id == cast(StockIn.id, String),
                    AuditLog.target_table == "stock_in"
                )
            ).scalar_subquery()

            statement = select(
                select(Product.name).select_from(StockIn).where(StockIn.inventory_id == Product.id).scalar_subquery().label("product_name"),
                StockIn.inventory_id,
                StockIn.quantity_received,
                emp_subquery.label("employee_id"),
                StockIn.created_at
            )
            result = await self.session.execute(statement)
            data_list = []
            for row in result:
                data_list.append({
                    "product_name":  row[0],
                    "inventory_id":  row[1],
                    "quantity": row[2],
                    "employee_id":   row[3],
                    "created_at":   str(row[4]),
                })
            return data_list
        except IntegrityError as e:
            LOG.critical(e)
            raise RecordException

    async def get_weekly(self):
        
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total"), Product.name).where(and_(
                    StockIn.created_at > (datetime.datetime.now()- timedelta(weeks=1)).replace(
                        hour=0, minute=0, second=0, microsecond=0),
                    Product.id == StockIn.inventory_id)).group_by(StockIn.inventory_id)
            result = (await self.session.execute(statement))
            data_list = []
            
            for row in result:
                data_dict = {
                    "quantity":row[0],
                    "product_name":row[1]
                }
                data_list.append(data_dict)
            
            return data_list
        except IntegrityError as e:
            raise RecordException      
        
    async def get_monthly(self):
        
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total"), Product.name).where(and_(
                    StockIn.created_at > (datetime.datetime.now()- timedelta(weeks=4)).replace(
                        hour=0, minute=0, second=0, microsecond=0),
                    Product.id == StockIn.inventory_id)).group_by(StockIn.inventory_id)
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
        
    async def get_day(self, payload : dict):
        
        try:
            statement = select(func.sum(
                StockIn.quantity_received).label("Total")).where(and_(
                    StockIn.created_at >=(
                        datetime.datetime.now()-timedelta(days=payload.get("days") or 0)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                    StockIn.created_at < (datetime.datetime.now()-timedelta(days=(payload.get("days") or 0)-1)).replace(
                            hour=0, minute=0, second=0, microsecond=0),
                        StockIn.inventory_id == payload.get("inventory_id"))
                            ).group_by(StockIn.inventory_id)
                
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
        
    async def get_all_of_key(self, primary_key : any):
        try:
            statement = select(func.sum(StockIn.quantity_received)).where(StockIn.inventory_id == primary_key)

            return (await self.session.execute(statement)).scalar_one_or_none()
        except:
            raise