"""Shared module class for employee roles, enables transmitting raw class data into the requests"""
from dataclasses import dataclass
from shared.types import *
from pydantic import BaseModel, Field

class Login(BaseModel):
    id : str = Field(min_length=3, max_length=50)
    password : str = Field(min_length=8, max_length=32)

@dataclass
class FindEmployee:
    id : str = Field(min_length=3, max_length=50)
    
@dataclass
class CreateEmployee:
    role_id     : int
    name        : str
    employee_id : str = Field(min_length=3, max_length=50)
    password    : str = Field(min_length=8)
    contact     : str | None = None
    email       : str | None = None
    
@dataclass
class UpdateEmployee:
    employee_id : str = Field(min_length=3, max_length=50)
    name        : str | None = None
    contact     : str | None = None
    email       : str | None = None
    
def group_by_code(d: dict) -> dict:
    name = d.pop("code", None) or ""
    return {name: d} if d else {name: {}}