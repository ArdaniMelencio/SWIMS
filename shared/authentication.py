from functools import wraps
from enum import Enum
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


PERMISSIONS = [        
    #  ###### SYSTEMS ######  # 
    
    ## Employee CRUD
    Permission(code="system.employee.create", resource="employee", action="create", category="system"),
    Permission(code="system.employee.read"  , resource="employee", action="read",   category="system"),
    Permission(code="system.employee.update", resource="employee", action="update", category="system"),
    Permission(code="system.employee.delete", resource="employee", action="delete", category="system"),
    # Platform CRUD
    Permission(code="system.platform.create", resource="platform", action="create", category="system"),
    Permission(code="system.platform.read", resource="platform", action="read", category="system"),
    Permission(code="system.platform.update", resource="platform", action="update", category="system"),
    Permission(code="system.platform.delete", resource="platform", action="delete", category="system"),
    
    # Product CRUD
    Permission(code="inventory.product.create", resource="product", action="create", category="inventory"),
    Permission(code="inventory.product.read", resource="product", action="read", category="inventory"),
    Permission(code="inventory.product.update", resource="product", action="update", category="inventory"),
    Permission(code="inventory.product.delete", resource="product", action="delete", category="inventory"),
    
    # Display Permissions
    Permission(code="inventory.summary.generate", resource="summary", action="generate", category="inventory"),
    Permission(code="inventory.summary.display", resource="summary", action="display", category="inventory")
    ]
        

def get_hashed(entry : str) -> str:
    
    return bcrypt.hashpw(entry.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

