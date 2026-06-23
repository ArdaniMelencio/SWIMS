import datetime
from typing import Optional
from pydantic import BaseModel, Field

class CustomerSchema(BaseModel):
    name : str
    contact : str    

class OrderSchema(BaseModel):
    waybill  : str
    courier  : str
    platform : str
    sku      : str
    quantity : int = 0
    
class RTSSchema(BaseModel):
    reason : str

class CreateRTS(BaseModel):
    customer : CustomerSchema
    order : OrderSchema 
    rts : RTSSchema
    
class UpdateRTS(BaseModel):
    order_id : str 
    received_date : Optional[str] = None
    call_date : Optional[str] = None
    reason : Optional[str] = None
    status : Optional[str] = None