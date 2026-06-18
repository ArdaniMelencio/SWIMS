from pydantic import BaseModel

class CreateInventory(BaseModel):
    sku            :    str
    warehouse_id   :    int
    system_count   :    int

class ReadInventory(BaseModel):
    sku: str | None = None
    system_count: int | None = None
    
class CreateStockIn(BaseModel):
    inventory_id : str 
    quantity_received : int
    
class CreateStockOut(BaseModel):
    inventory_id : str
    quantity_out : int
    
class CreateStockPull(BaseModel):
    inventory_id : str
    quantity_pulled : int
    
class GetInventoryID(BaseModel):
    inventory_id : str