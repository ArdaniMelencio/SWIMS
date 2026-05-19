from functools import wraps
from enum import Enum
from typing import List
from backend.db.models import Permission
from shared.log_handler import log
import os, bcrypt

def requires(permission):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            print(function.__init__)
            if permission in args[0]:
                return function(*args, **kwargs)
            print(args)
        return wrapper
    return decorator
   
SCHEMES = {
    "system" : {
        "category" : "system",
        "resource" : ["employee", "platform"]
        },
    "inventory" : {
        "category" : "inventory",
        "resource" : ["product", "summary"]    
        }
    }

ACTIONS = {
    "employee" : ["create", "read", "update", "delete"],
    "platform" : ["create", "read", "update", "delete"],
    "product"  : ["create", "read", "update", "delete"],
    "summary"  : ["generate", "display"]
    }

PERMISSIONS: List[Permission] = [
    Permission(
        code=f"{category}.{resource}.{action}",
        resource=resource,
        action=action,
        category=category)
    for category, info in SCHEMES.items()
    for resource in info["resource"]
    for action in ACTIONS[resource]
    ]


class PERMISSION_ENUM(str, Enum):
    
    CREATE_EMPLOYEE = "system.employee.create"
    READ_EMPLOYEE   = "system.employee.read"
    UPDATE_EMPLOYEE = "system.employee.update"
    DELETE_EMPLOYEE = "system.employee.delete"
    
