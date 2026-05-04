from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, ForeignKey

Base = declarative_base()

class Employees(Base):
    __tablename__ = "employees"
    employee_id   = Column(String, primary_key=True)
    employee_name = Column(String, nullable=False)
    email         = Column(String, nullable=False)
    number        = Column(Integer, nullable=False)
    role          = Column(String, nullable=False)
    
class SKU(Base):
    __tablename__ = "SKU"
    pass

class Inventory(Base):
    __tablename__ = "inventory"
    pass

class Warehouse(Base):
    __tablename__ = "warehouse"
    
class Order(Base):
    __tablename__ = "order"
    
class OrderItem(Base):
    __tablename__ = "order_item"