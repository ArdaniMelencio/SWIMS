from enum import Enum

class Roles(Enum):
    ADMIN = "administrator"
    STAFF = "staff"
    
class Status(Enum):
    SHIPPED = "Shipped"
    
class Category(Enum):
    HAIRCARE = "Hair Care"
    SKINCARE = "Skin Care"