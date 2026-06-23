from typing import Any


class DomainException(Exception):
    """Base for domain-specific errors"""

class RecordException(DomainException):
    """Base for Record errors"""

class EmployeeException(DomainException):
    """Base for Employee-specific errors"""

class WarehouseException(DomainException):
    """Base for Warehouse-specific errors"""

class RedisException(DomainException):
    """Base for Redis-specific errors"""
    
############################################################################
    
class IncorrectToken(DomainException):
    def __init__(self):
        super().__init__(f"Token type incorrect")

class RecordNotFound(RecordException):
    def __init__(self, model_type : Any, id : Any):
        super().__init__(f"{model_type}: Record '{id}' not found")
        self.username = id # <---- CHANGE, STOLEN FROM EMPLOYEENOTFOUND ERROR

class NoRecords(RecordException):
    def __init__(self, entry = ""):
        super().__init__(f"No entries {entry} in table")
        
class RecordCreateError(RecordException):
    def __init__(self, exc = None):
        super().__init__(f"Invalid Creation {exc}")
        
class RecordUpdateError(RecordException):
    def __init__(self):
        super().__init__(f"Could not update record")

class RecordDeleteError(RecordException):
    def __init__(self, id : Any):
        super().__init__(f"Could not delete record '{id}'")

class RecordExists(RecordException):
    def __init__(self, model_type : Any, id : Any):
        super().__init__(f"Record of {model_type} with id '{id}' already exists")

############################################################################
        
class InvalidCredentials(EmployeeException):
    def __init__(self):
        super().__init__(f"Invalid Credentials!")
        
class EmployeeNoPermission(EmployeeException):
    def __init__(self):
        super().__init__(f"Employee doesn't have required permission")
    
class ActiveUserError(EmployeeException):
    def __init__(self):
        super().__init__("Selected current user!")
      
############################################################################
        
class WarehouseNotFound(WarehouseException):
    def __init__(self):
        super().__init__(f"Warehouse record does not exist")
        
class WarehouseCreateError(WarehouseException):
    def __init__(self):
        super().__init__(f"Warehouse record creation failed")
        
############################################################################
    
class SessionNotExists(RedisException):
    def __init__(self):
        super().__init__(f"Redis session does not exist")

class InventoryStockLow(RecordException):
    def __init__(self):
        super().__init__(f"Inventory stock is lower than stock out")

class StockPullLow(InventoryStockLow):
    def __init__(self):
        super().__init__()