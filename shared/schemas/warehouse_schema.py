from typing import Optional
from shared.types import *
from pydantic import BaseModel, Field
from enum import Enum


class CreateWarehouse(BaseModel):
    address     : str | None = None
    contact     : str | None = None
    capacity    : int | None = None
    status      : str = "Active"

class UpdateWarehouse(BaseModel):
    id          : int
    address     : Optional[str] = Field(None)
    contact     : Optional[str] = Field(None)
    capacity    : int | None = None

class FindWarehouse(BaseModel):
    id          : int