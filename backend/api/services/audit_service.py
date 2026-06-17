from sqlalchemy import select
from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.core.exceptions import NoRecords
from backend.db.models          import AuditLog
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService
from shared.log_handler import LOG

class AuditLogService(BaseService[AuditLog]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(AuditLog, session)

    async def get_audits_by_order(self):
        
        statement = select(AuditLog, AuditLog.created_at).order_by(AuditLog.created_at.desc()).limit(2)
        try:
            result = (await self.session.execute(statement)).scalars().all()
            return result
        except Exception as e:
            LOG.critical(e)
            raise NoRecords