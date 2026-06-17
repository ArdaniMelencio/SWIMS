from pydantic import BaseModel

class CreateInventory(BaseModel):
    sku            :    str
    warehouse_id   :    int
    system_count   :    int

class ReadInventory(BaseModel):
    sku: str | None = None
    system_count: int | None = None