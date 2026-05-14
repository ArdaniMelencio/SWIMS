class DomainException(Exception):
    """Base for domain-specific errors"""
    
class UserNotFoundException(DomainException):
    def __init__(self, id : str):
        super().__init__(f"User '{id}' not found")
        self.username = id
        
class InvalidCredentialsException(DomainException):
    def __init__(self):
        super().__init__(f"Invalid Credentials!")
        
class InvalidCreation(DomainException):
    def __init__(self):
        super().__init__(f"Invalid Creation!")
    
class ActiveUserException(DomainException):
    def __init__(self):
        super().__init__("Selected current user!")