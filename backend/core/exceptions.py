class DomainException(Exception):
    """Base for domain-specific errors"""

class EmployeeException(DomainException):
    """Base for Employee-specific errors"""

class WarehouseException(DomainException):
    """Base for Warehouse-specific errors"""

class RedisException(DomainException):
    """Base for Redis-specific errors"""
    
############################################################################

class EmployeeNotFound(EmployeeException):
    def __init__(self, id : str):
        super().__init__(f"User '{id}' not found")
        self.username = id
        
class InvalidCredentials(EmployeeException):
    def __init__(self):
        super().__init__(f"Invalid Credentials!")
        
class EmployeeNoPermission(EmployeeException):
    def __init__(self):
        super().__init__(f"Employee doesn't have required permission")
        
class EmployeeCreateError(EmployeeException):
    def __init__(self):
        super().__init__(f"Invalid Creation!")
    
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