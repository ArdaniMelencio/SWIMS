from enum import Enum

class Roles(Enum):
    ADMIN = 0
    STAFF = 1
    
class Status(Enum):
    SHIPPED = "Shipped"
    
class Category(Enum):
    HAIRCARE = "Hair Care"
    SKINCARE = "Skin Care"