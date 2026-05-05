# Base imports
from datetime import datetime, date

# Shared modules
from shared.types import *

# Dependencies
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey, func
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column

Base = declarative_base()

class Customer(Base):
    """ORM Class for Customers
    
    Definition:
     - The literal customer for each order produced within the inventory system
     - #Link to docs here later#
     
    Arguments:
     - customer_id (int) - Surrogate key
     - customer_name (str) - Customer name
     - contact_number (int) - Customer's contact number, must be valid
     - physical_address (str) - Customer's delivery address"""
     
    __tablename__ = "customer"
    customer_id         : Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_name       : Mapped[str] = mapped_column(String, nullable=False)
    contact_number      : Mapped[int] = mapped_column(Integer, nullable=False)
    physical_address    : Mapped[str] = mapped_column(String, nullable=False)

class Employees(Base):
    """ORM Class for Employees"""
    __tablename__ = "employees"
    employee_id         : Mapped[str] = mapped_column(String, primary_key=True)
    employee_name       : Mapped[str] = mapped_column(String, nullable=False)
    email               : Mapped[str] = mapped_column(String, nullable=False)
    number              : Mapped[int] = mapped_column(Integer, nullable=False)
    role                : Mapped[Roles] = mapped_column(String, nullable=False)
    
class Product(Base):
    """ORM Class for Customers"""
    __tablename__ = "product"
    stock_keeping_unit  : Mapped[str] = mapped_column(String(30), primary_key=True)
    description         : Mapped[str] = mapped_column(String(300), nullable=False)
    category            : Mapped[Category] = mapped_column(String, nullable=False)
    unit_price          : Mapped[float] = mapped_column(Float, nullable=False)
    
class Warehouse(Base):
    __tablename__ = "warehouse"
    warehouse_id        : Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_address   : Mapped[str] = mapped_column(String(100), nullable=False) 
    
class Platform(Base):
    __tablename__ = "platform"
    platform_id         : Mapped[int] = mapped_column(Integer, primary_key=True)
    platform_name       : Mapped[str] = mapped_column(String(20), nullable=False)
    
class BundleInstance(Base):
    __tablename__ = "bundle_instance"
    bundle_id           : Mapped[int] = mapped_column(Integer, primary_key=True)
    bundle_name         : Mapped[str] = mapped_column(String(30), nullable=False)
    bundle_price        : Mapped[float] = mapped_column(Float, nullable=False)
    
class Supplier(Base):
    __tablename__ = "supplier"
    supplier_id         : Mapped[int] = mapped_column(Integer, primary_key=True)
    location            : Mapped[str] = mapped_column(String, nullable=False)
    
# With foreign starts here
class Inventory(Base):
    __tablename__ = "inventory"
    inventory_id        : Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.warehouse_id",
            ondelete="CASCADE",
            onupdate="CASCADE"
        ),
        nullable=True
    ) 
    stock_keeping_unit  : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "Product.stock_keeping_unit",
            ondelete="CASCADE",
            onupdate="CASCADE"
        ),
        nullable=False
    )
    physical_stock  = mapped_column(Integer, nullable=False)
    forecasted_stock= mapped_column(Integer, nullable=False)
    last_count_date = mapped_column(Integer, nullable=False)
    
class Order(Base):
    __tablename__ = "order"
    order_id            = mapped_column(Integer, primary_key=True)
    
    platform_order_id   = mapped_column(String, nullable=True)
    order_date          : Mapped[datetime] = mapped_column(
                                                DateTime(timezone=True),
                                                server_default=func.now(),
                                                nullable=False
                                            )
    order_status        : Mapped[str] = mapped_column(nullable=False)


#class OrderItem(Base):
#    __tablename__ = "order_item"
#    
#class ProductBundle(Base):
#    __tablename__ = "product_bundle"
#    
#class Batch(Base):
#    __tablename__ = "batch"
#    
#class Acknowledgement(Base):
#    __tablename__ = "acknowledgement"
#    
#class Transaction(Base):
#    __tablename__ = "transaction"
#    
#class StockCount(Base):
#    __tablename__ = "stock_count"
#    
#class Fulfillment(Base):
#    __tablename__ = "fulfillment"
#    
#class ReturnToSeller(Base):
#    __tablename__ = "return_to_seller"
#    
#class AuditLog(Base):
#    __tablename__ = "audit_log"
