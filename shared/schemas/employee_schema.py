"""Shared module class for employee roles, enables transmitting raw class data into the requests"""
from dataclasses import dataclass
from typing import Optional
from shared.types import *
from pydantic import BaseModel, Field, model_validator
from enum import Enum

class EmployeeActiveState(str, Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

class Login(BaseModel):
    id       : str = Field(min_length=3, max_length=50)
    pwd_hash : str = Field(min_length=8, max_length=32)

class Logout(BaseModel):
    id       : str = Field(min_length=3, max_length=50)

class DeleteEmployee(BaseModel):
    id : str = Field(min_length=3, max_length=50)
    
class CreateEmployee(BaseModel):
    role_id     : int
    id          : str = Field(min_length=3, max_length=32)
    name        : str = Field(min_length=3, max_length=50)
    pwd_hash    : str = Field(min_length=8)
    contact     : str | None = None
    email       : str | None = None
    status      : str = EmployeeActiveState.ACTIVE
        
class UpdateEmployee(BaseModel):
    id : str = Field(min_length=3, max_length=50)
    name        : Optional[str] = Field(None, min_length=3, max_length=50)
    contact     : Optional[str] = Field(None)
    email       : Optional[str] = Field(None)
    