from sqlalchemy.ext.asyncio     import AsyncSession
from sqlalchemy.exc             import IntegrityError
from sqlalchemy                 import select

from backend.core.exceptions    import WarehouseCreateError, WarehouseNotFound
from backend.db.models          import Warehouse
from shared.schemas             import CreateWarehouse, FindWarehouse

async def create_warehouse_service(warehouse : CreateWarehouse, session : AsyncSession):
    
    if (await session.execute(select(Warehouse).where(Warehouse.address == warehouse.address))).scalar_one_or_none():
        raise WarehouseCreateError
    
    try:
        session.add(Warehouse(
            address=warehouse.address,
            contact=warehouse.contact
        ))
    except IntegrityError as e:
        raise WarehouseCreateError from e
    
async def read_warehouse_service(session : AsyncSession):
    
    result = await session.execute(
        select(Warehouse)
            .order_by(Warehouse.address)
        )
    
    session_data = result.scalars().all()
    
    payload = [
            {"id" : warehouse.id,
             "address" : warehouse.address,
             "contact" : warehouse.contact,
             "status"  : warehouse.status} for warehouse in session_data
        ]
    
    return payload

# Add update later on

async def delete_warehouse_service(warehouse : FindWarehouse, session : AsyncSession):
    
    result = (await session.execute(
        select(Warehouse)
            .where(Warehouse.id == warehouse.id)
        )).scalar_one_or_none
    
    if result == None:
        raise WarehouseNotFound
    
    await session.delete(result)