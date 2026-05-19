from sqlalchemy.ext.asyncio     import AsyncSession
from sqlalchemy.exc             import IntegrityError
from sqlalchemy                 import select

from backend.core.exceptions    import CreateWarehouseException
from backend.db.models          import Warehouse
from shared.schemas             import CreateWarehouse

async def create_warehouse_service(warehouse : CreateWarehouse, session : AsyncSession):
    
    if (await session.execute(select(Warehouse).where(Warehouse.address == warehouse.address))).scalar_one_or_none():
        raise CreateWarehouseException
    
    try:
        session.add(Warehouse(
            address=warehouse.address,
            contact=warehouse.contact
        ))
    except IntegrityError as e:
        raise CreateWarehouseException from e
    