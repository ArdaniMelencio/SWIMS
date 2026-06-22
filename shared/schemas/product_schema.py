from pydantic import BaseModel, Field


class CreateProduct(BaseModel):
    id          : str = Field(min_length=3, max_length=32)
    name        : str = Field(min_length=3, max_length=50)
    description : str | None = None
    product_type: str | None = None
    price       : float
    
class UpdateProduct(BaseModel):
    id          : str = Field(min_length=3, max_length=32)
    name        : str = Field(min_length=3, max_length=50)
    description : str | None = None
    product_type: str | None = None
    price       : float
    
class DeleteProduct(BaseModel):
    id          : str = Field(min_length=3, max_length=32)