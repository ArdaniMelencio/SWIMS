"""Shared module class for employee roles, enables transmitting raw class data into the requests"""
from dataclasses import dataclass
from enum import Enum

class Roles(Enum):
    ADMIN = "admin"
    STAFF = "staff"

@dataclass
class Employee:
    employee_id : int
    name        : str
    email       : str
    pwd_hash    : str
    role        : Roles = Roles.STAFF
    
    
