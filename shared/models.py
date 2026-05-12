"""Shared module class for employee roles, enables transmitting raw class data into the requests"""
from dataclasses import dataclass
from shared.types import *
from pydantic import BaseModel, Field

class FindEmployee(BaseModel):
    name : str = Field(min_length=3, max_length=50)

@dataclass
class ModelEmployee:
    employee_id : str
    name        : str
    role        : int
    
    
