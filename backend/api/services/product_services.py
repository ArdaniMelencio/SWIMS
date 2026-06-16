from sqlalchemy.ext.asyncio     import AsyncSession
from fastapi                    import Depends

from backend.db.models          import Product
from backend.db.session_helper  import as_session
from backend.api.services.base_service import BaseService

class ProductService(BaseService[Product]):
    
    def __init__(self, session : AsyncSession = Depends(as_session)):
        super().__init__(Product, session)
