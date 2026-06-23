from datetime import datetime
import json
from typing import Any, Optional
from shiboken6 import Object
from sqlalchemy import and_, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends
from sqlalchemy.orm import selectinload, state

from backend.api.services.audit_service import AuditLogService
from backend.api.services.customer_service import CustomerService
from backend.api.services.order_service import OrderService
from backend.core.exceptions import NoRecords, RecordException, RecordUpdateError
from backend.db.models          import AuditLog, Customer, Order, ReturnToSeller
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService, ModelType
from shared.log_handler import LOG
from shared.schemas.rts_schema import CreateRTS

class RTSService(BaseService[ReturnToSeller]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(ReturnToSeller, session)
        
    async def records(self, payload : CreateRTS, auth : dict):
        
        customer_service = CustomerService(self.session)
        order_service = OrderService(self.session)
        
        customer = await customer_service.create(payload.customer.model_dump())
        order = await order_service.get(payload.order.waybill) or \
                await order_service.create(payload.order.model_dump())
        
        rts : dict = payload.rts.model_dump()
        rts["customer_id"] = customer.id
        rts["order_id"] = order.id
        
        result = await super().create(rts)
        LOG.debug(f"[RTS] Created RTS id={result.id}")

        audit = AuditLogService(self.session)
        audit_entry = await audit.create({
            "event_type":"create",
            "employee_id": auth.get("emp_id"),
            "resource_type":"rts",
            "target_table":"return_to_seller",
            "target_id": str(result.id),
            "old_value":"None",
            "new_value":json.dumps({"item":str(self.model)})
        })
        
        return result
    
    async def view_records(self):
        try:
            statement = select(
                Order.id,
                Order.platform,
                Order.sku,
                Order.quantity,
                Customer.name,
                Customer.contact,
                ReturnToSeller.reason,
                select(AuditLog.employee_id).where(
                    and_(
                        AuditLog.target_table == "return_to_seller",
                        AuditLog.target_id == ReturnToSeller.id
                    )).scalar_subquery().label("employee_id")
                ).select_from(ReturnToSeller
                    ).join(Order, Order.id == ReturnToSeller.order_id
                    ).join(Customer, Customer.id == ReturnToSeller.customer_id)
            result = await self.session.execute(statement)
            data_list = []
            for row in result:
                data_list.append({
                    "waybill":row[0],
                    "platform":row[1],
                    "product_id":row[2],
                    "quantity":row[3],
                    "customer_name":row[4],
                    "customer_contact":row[5],
                    "reason":row[6],
                    "employee_id":row[7]
                })
            
            return data_list
            
        except IntegrityError:
            raise RecordException
    
    async def status(self, payload : dict):
        try:            
            payload["call_date"] = datetime.fromisoformat(payload["call_date"])
            payload["received_date"] = datetime.fromisoformat(payload["received_date"])
            
            return await super().update(payload['id'], payload)
            
        except Exception as e:
            LOG.critical(e)
            raise RecordException
        
    async def view_status(self):
        try:            
            statement = select(
                ReturnToSeller.id,
                Order.id,
                ReturnToSeller.reason,
                ReturnToSeller.received_date,
                ReturnToSeller.call_date,
                ReturnToSeller.status,
                select(AuditLog.employee_id).where(
                    and_(
                        AuditLog.target_table == "return_to_seller",
                        AuditLog.target_id == ReturnToSeller.id
                    )).scalar_subquery().label("employee_id")                
                ).select_from(ReturnToSeller
                    ).join(Order, Order.id == ReturnToSeller.order_id)
            result = await self.session.execute(statement)
            data_list = []
            for row in result:
                data_list.append({
                    "id":row[0],
                    "waybill":row[1],
                    "reason":row[2],
                    "received_date":row[3],
                    "call_date":row[4],
                    "status":row[5],
                    "employee_id":row[6]
                })
            
            return data_list
            
        except IntegrityError:
            raise RecordException      


    async def update_by_waybill(self, primary_key : Any, payload : dict) -> Optional[Object]:
        
        if not (await self.session.execute(select(self.model).where(self.model.order_id == primary_key))).scalar_one_or_none():
            raise NoRecords(primary_key)
        
        payload["received_date"] = datetime.strptime(payload["received_date"],  "%Y-%m-%d")
        payload["call_date"] = datetime.strptime(payload["call_date"],  "%Y-%m-%d" )
        
        try:
            statement = (update(self.model)
                            .where(self.model.order_id == primary_key) # type: ignore[misc]
                            .values(**payload)
                    )
            
            await self.session.execute(statement)
            await self.session.flush()
            await self.session.commit()
            return (await self.session.execute(select(self.model).where(self.model.order_id == primary_key))).scalar_one_or_none()
        except NoRecords as e:
            
            LOG.critical("NOREC", e)
        except Exception as e:
            
            LOG.critical(e)
            await self.session.rollback()
            raise RecordUpdateError