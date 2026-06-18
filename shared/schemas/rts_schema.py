from pydantic import BaseModel, Field

class CustomerSchema(BaseModel):
    name : str
    contact : str    

class OrderSchema(BaseModel):
    waybill : str
    courier : str
    platform : str
    
class RTSSchema(BaseModel):
    reason : str

class CreateRTS(BaseModel):
    customer : CustomerSchema
    order : OrderSchema 
    rts : RTSSchema