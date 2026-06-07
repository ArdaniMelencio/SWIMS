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
        "resource" : ["employee", "platform", "warehouse", "supplier", "role", "recovery"]
        },
    "inventory" : {
        "category" : "inventory",
        "resource" : ["product", "stocks", "transaction", "stockcount", "summary"]    
        }
    }

CRUD = ["create", "read", "update", "delete"]

ACTIONS = {
    "employee" : CRUD,
    "platform" : CRUD,
    "warehouse": CRUD,
    "supplier" : CRUD,
    "role"     : CRUD,
    "recovery" : ["generate"],
    "product"  : CRUD,
    "stocks"   : CRUD,
    "transaction": ["in", "pull", "out"],  
    "stockcount" : CRUD,
    "summary"    : ["generate", "display"]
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