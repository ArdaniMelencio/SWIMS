from ast import Dict
from typing import List

from sqlalchemy import Integer, String, and_, case, cast, func, literal, select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.core.exceptions import DomainException, NoRecords
from backend.db.models          import AuditLog, Employee, Product, ReturnToSeller, StockIn, StockOut, StockPull
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class AuditLogService(BaseService[AuditLog]):

    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(AuditLog, session)

    async def get_audits_by_order(self) -> List[Dict]:
        """
        Audit log by orders function

        Returns
        -------
         - List[Audits]

        Raises
        ------
         - NoRecords
         - DomainException
        """   
        try: 
            statement = select(AuditLog.employee_id, AuditLog.event_type, AuditLog.target_table, AuditLog.target_id, case(
                (AuditLog.target_table == "stock_in", select(StockIn.quantity_received).where(StockIn.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_out", select(StockOut.quantity_out).where(StockOut.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_pull",select(StockPull.uantity_pulled).where(StockPull.id==AuditLog.target_id).scalar_subquery()), 
                else_=0).label("quantity"),
                case(
                (AuditLog.target_table == "stock_in", select(StockIn.inventory_id).where(StockIn.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_out", select(StockOut.inventory_id).where(StockOut.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_pull",select(StockPull.inventory_id).where(StockPull.id==AuditLog.target_id).scalar_subquery()), 
                else_=0).label("inventory_id"),
                case(
                (AuditLog.target_table == "stock_in", select(Product.name).where(Product.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_out", select(Product.inventory_id).where(Product.id==AuditLog.target_id).scalar_subquery()), 
                (AuditLog.target_table == "stock_pull",select(Product.inventory_id).where(Product.id==AuditLog.target_id).scalar_subquery()), 
                else_=0).label("product_name"),
                    ).order_by(AuditLog.created_at.desc()).limit(15)
            
            result = (await self.session.execute(statement))
            data_list = []
            for row in result:
                if row[6]!=None:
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

    async def get_full_audit_logs(self) -> List:
        """
        Audit log full-report function

        Returns
        -------
         - List[Audits]

        Raises
        ------
         - NoRecords
         - DomainException
        """   
        try:
            common = [
                AuditLog.employee_id,
                Employee.name.label("employee_name"),
                AuditLog.target_table.label("action"),
            ]

            stockins = select(
                StockIn.inventory_id.label("sku"),
                StockIn.quantity_received.label("quantity"),
                *common,
                StockIn.created_at,
            ).join(
                AuditLog,
                and_(
                    AuditLog.target_table == "stock_in",
                    AuditLog.target_id == cast(StockIn.id, String),
                ),
            ).join(Employee, Employee.id == AuditLog.employee_id)

            stockouts = select(
                StockOut.inventory_id.label("sku"),
                StockOut.quantity_out.label("quantity"),
                *common,
                StockOut.created_at,
            ).join(
                AuditLog,
                and_(
                    AuditLog.target_table == "stock_out",
                    AuditLog.target_id == cast(StockOut.id, String),
                ),
            ).join(Employee, Employee.id == AuditLog.employee_id)

            stockpulls = select(
                StockPull.inventory_id.label("sku"),
                StockPull.quantity_pulled.label("quantity"),
                *common,
                StockPull.created_at,
            ).join(
                AuditLog,
                and_(
                    AuditLog.target_table == "stock_pull",
                    AuditLog.target_id == cast(StockPull.id, String),
                ),
            ).join(Employee, Employee.id == AuditLog.employee_id)

            qty_from_reason = cast(
                func.substr(
                    ReturnToSeller.reason,
                    func.instr(ReturnToSeller.reason, "Qty: ") + 5
                ),
                Integer
            ).label("quantity")

            rts = select(
                ReturnToSeller.order_id.label("sku"),
                qty_from_reason,
                *common,
                ReturnToSeller.created_at,
            ).join(
                AuditLog,
                and_(
                    AuditLog.target_table == "return_to_seller",
                    AuditLog.target_id == cast(ReturnToSeller.id, String),
                ),
            ).join(Employee, Employee.id == AuditLog.employee_id)

            union_subq = stockins.union(stockouts, stockpulls, rts).subquery()
            statement = select(union_subq).order_by(union_subq.c.created_at.desc())
            result = await self.session.execute(statement)

            data_list = []
            for row in result:
                LOG.debug(f"[AUDIT] row: {list(row)}")
                data_list.append({
                    "sku":           row[0],
                    "quantity":      row[1],
                    "employee_id":   row[2],
                    "employee_name": row[3],
                    "action":        row[4],
                    "created_at":    str(row[5]),
                })
            LOG.debug(f"[AUDIT] total rows returned: {len(data_list)}")
            return data_list
        except IntegrityError as e:
            raise NoRecords
        except Exception as e:
            LOG.critical(e)
            raise DomainException
