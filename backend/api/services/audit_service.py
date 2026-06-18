from sqlalchemy import Case, select, case
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.core.exceptions import NoRecords
from backend.db.models          import AuditLog, StockIn, StockOut, StockPull
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class AuditLogService(BaseService[AuditLog]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(AuditLog, session)

    async def get_audits_by_order(self):
        
        
        try:
            statement = select(AuditLog.employee_id, AuditLog.event_type, AuditLog.target_table, AuditLog.target_id, case(
                (AuditLog.target_table == "stock_in", select(StockIn.quantity_received).where(StockIn.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_out", select(StockOut.quantity_out).where(StockOut.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_pull",select(StockPull.quantity_pulled).where(StockPull.id==AuditLog.target_id).scalar_subquery()), 
                else_=0).label("quantity"),
                case(
                (AuditLog.target_table == "stock_in", select(StockIn.inventory_id).where(StockIn.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_out", select(StockOut.inventory_id).where(StockOut.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_pull",select(StockPull.inventory_id).where(StockPull.id==AuditLog.target_id).scalar_subquery()), 
                else_=0).label("inventory_id"),
                               ).order_by(AuditLog.created_at.desc()).limit(2)
            
            result = (await self.session.execute(statement))
            data_list = []
            for row in result:
                data_list.append({
                    "employee_id":row[0],
                    "event_type":row[1],
                    "target_table":row[2],
                    "target_id":row[3],
                    "quantity":row[4],
                    "inventory_id":row[5]
                })
            return data_list
        except Exception as e:
            LOG.critical(e)
            raise NoRecords