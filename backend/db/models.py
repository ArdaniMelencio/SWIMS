# Base imports
from datetime import datetime
from enum import Flag

# Shared modules
from shared.types import *

# Dependencies
from sqlalchemy import Integer, String, Float, DateTime, ForeignKey, func, true
from sqlalchemy.orm import MappedClassProtocol, MappedCollection, declarative_base, relationship, Mapped, mapped_column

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
    
    order = relationship("Order", back_populates="customer")
    

class Employee(Base):
    """ORM Class for Employees"""
    __tablename__ = "employee"
    employee_id         : Mapped[str] = mapped_column(String, primary_key=True)
    employee_name       : Mapped[str] = mapped_column(String, nullable=False)
    email               : Mapped[str] = mapped_column(String, nullable=False)
    number              : Mapped[int] = mapped_column(Integer, nullable=False)
    created_at          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    last_login          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    employee_status     : Mapped[str] = mapped_column(String, nullable=True)
    roleID              : Mapped[int] = mapped_column(Integer, nullable=False)
    
class Role(Base):
    """ORM Class for Role ID"""
    __tablename__ = "role"
    role_id             : Mapped[int] = mapped_column(Integer, primary_key=True)
    role_name           : Mapped[str] = mapped_column(String(20), nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)
    
    role_permission = relationship("RolePermission", back_populates="role")
    
class Permission(Base):
    """ORM Class for Permissions"""    
    __tablename__ = "permission"
    permission_id       : Mapped[int] = mapped_column(Integer, primary_key=True)
    permission_name     : Mapped[str] = mapped_column(String(30), nullable=False)
    
    role_permission = relationship("RolePermission", back_populates="permission")

class RolePermission(Base):
    """ORM Class for Junction Table of Roles and Permissions"""
    __tablename__ = "role_permission"
    role_permission_id  : Mapped[int] = mapped_column(Integer, primary_key=True)
    role_id             : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "role.role_id",
            ondelete="RESTRICT"
        ),
        nullable=False
    )
    permission_id       : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "permission.permission_id",
            ondelete="RESTRICT"
        ),
        nullable=False
    )

    role = relationship("Role", back_populates="role_permission")
    permission = relationship("Permission", back_populates="role_permission")

class Product(Base):
    """ORM Class for Customers"""
    __tablename__ = "product"
    stock_keeping_unit  : Mapped[str] = mapped_column(String(30), primary_key=True)
    description         : Mapped[str] = mapped_column(String(300), nullable=False)
    category            : Mapped[str] = mapped_column(String, nullable=True)
    unit_price          : Mapped[float] = mapped_column(Float, nullable=False)
    
class Warehouse(Base):
    __tablename__ = "warehouse"
    warehouse_id        : Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_address   : Mapped[str] = mapped_column(String(100), nullable=False) 
    
    inventory = relationship("Inventory", back_populates="warehouse")
    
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
    physical_stock      : Mapped[int] = mapped_column(Integer, nullable=False)
    forecasted_stock    : Mapped[int] = mapped_column(Integer, nullable=False)
    last_count_date     : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.warehouse_id",
            ondelete="RESTRICT"
        ),
        nullable=True
    ) 
    stock_keeping_unit  : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.stock_keeping_unit",
            ondelete="RESTRICT"
        ),
        nullable=False
    )
    
    warehouse = relationship("Warehouse", back_populates="inventory")
    product   = relationship("Product")
    
class Order(Base):
    __tablename__ = "order"
    order_id            : Mapped[int] = mapped_column(Integer, primary_key=True)
    platform_order_id   : Mapped[int] = mapped_column(String, nullable=True)
    order_status        : Mapped[str] = mapped_column(nullable=False)
    order_date          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    platform_id         : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "platform.platform_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    customer_id         : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "customer.customer_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    platform = relationship("Platform")
    customer = relationship("Customer", back_populates="order")
    order_item = relationship("OrderItem", back_populates="order")


class OrderItem(Base):
    __tablename__ = "order_item"
    order_item_id       : Mapped[int] = mapped_column(Integer, primary_key=True)
    product_quantity    : Mapped[int] = mapped_column(Integer, nullable=False)
    discount            : Mapped[float] = mapped_column(Float, nullable=True)
    order_price         : Mapped[float] = mapped_column(Float, nullable=False)
    total_price         : Mapped[float] = mapped_column(Float, nullable=False)
    order_id            : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "order.order_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    stock_keeping_unit  : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.stock_keeping_unit",
            ondelete="RESTRICT"
        ),
        nullable=True,
        index=True
    )
    bundle_id           : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "bundle_instance.bundle_id",
            ondelete="RESTRICT"
        ),
        nullable=True,
        index=True
    )
    
    order = relationship("Order", back_populates="order_item")
    product = relationship("Product")
    bundle = relationship("BundleInstance")
    
    
class ProductBundle(Base):
    __tablename__ = "product_bundle"
    product_bundle_id   : Mapped[int] = mapped_column(Integer, primary_key=True)
    bundle_quantity     : Mapped[int] = mapped_column(Integer, nullable=False)
    bundle_id           : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "bundle_instance.bundle_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    stock_keeping_unit  : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.stock_keeping_unit",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    bundle = relationship("BundleInstance")
    product = relationship("Product")
    

class Batch(Base):
    __tablename__ = "batch"
    batch_id            : Mapped[int] = mapped_column(Integer, primary_key=True)
    quantity_received   : Mapped[int] = mapped_column(Integer, nullable=False)
    date_received       : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    expiry_date         : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    acknowledgement_id  : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "acknowledgement.acknowledgement_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    stock_keeping_unit  : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.stock_keeping_unit",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.employee_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    acknowledgement = relationship("Acknowledgement")
    product         = relationship("Product")
    employee        = relationship("Employee")
    
    
class Acknowledgement(Base):
    __tablename__ = "acknowledgement"
    acknowledgement_id  : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    placed_order        : Mapped[str] = mapped_column(String, nullable=False, index=True)
    ack_timestamp       : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    supplier_id         : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "supplier.supplier_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    supplier = relationship("Supplier")

class Transaction(Base):
    __tablename__ = "transaction"
    transaction_id      : Mapped[int] = mapped_column(Integer, primary_key=True)
    transaction_quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    transaction_type    : Mapped[str] = mapped_column(String, nullable=False)
    transaction_date    : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    batch_id            : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "batch.batch_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.employee_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    inventory_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "inventory.inventory_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    order_id            : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "order.order_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.warehouse_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    batch = relationship("Batch")
    employee = relationship("Employee")
    inventory = relationship("Inventory")
    order = relationship("Order")
    warehouse = relationship("Warehouse")
    
class StockCount(Base):
    __tablename__ = "stock_count"
    stock_count_id      : Mapped[int] = mapped_column(Integer, primary_key=True)
    system_quantity     : Mapped[int] = mapped_column(Integer, nullable=False)
    counted_quantity    : Mapped[int] = mapped_column(Integer, nullable=False)
    variance            : Mapped[float] = mapped_column(Float, nullable=False)
    count_date          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    count_type          : Mapped[str] = mapped_column(String, nullable=False)
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.warehouse_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.employee_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    batch_id            : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "batch.batch_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    stock_keeping_unit  : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.stock_keeping_unit",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    warehouse = relationship("Warehouse")
    employee  = relationship("Employee")
    batch     = relationship("Batch")
    product   = relationship("Product")
    
    
class Fulfillment(Base):
    __tablename__ = "fulfillment"
    waybill_number      : Mapped[str] = mapped_column(String, primary_key=True)
    courier_name        : Mapped[str] = mapped_column(String, nullable=True)
    packed_date         : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    released_date       : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    order_id            : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "order.order_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.employee_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.warehouse_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    order = relationship("Order")
    employee = relationship("Employee")
    warehouse = relationship("Warehouse")
    

class ReturnToSeller(Base):
    __tablename__ = "return_to_seller"
    rts_id              : Mapped[int] = mapped_column(Integer, primary_key=True)
    reason_of_return    : Mapped[str] = mapped_column(String(300), nullable=True)
    status              : Mapped[str] = mapped_column(String, nullable=False)
    call_date           : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    received_date       : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    waybill_number      : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "fulfillment.waybill_number",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    order_id            : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "order.order_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    fulfillment = relationship("Fulfillment")
    order       = relationship("Order")
    
class AuditLog(Base):
    __tablename__ = "audit_log"
    log_id              : Mapped[int] = mapped_column(Integer, primary_key=True)
    user_agent          : Mapped[str] = mapped_column(String, nullable=False)
    ip_address          : Mapped[str] = mapped_column(String, nullable=False)
    target_table        : Mapped[str] = mapped_column(String, nullable=False)
    target_id           : Mapped[str] = mapped_column(String, nullable=False)
    old_value           : Mapped[str] = mapped_column(String, nullable=False)
    new_value           : Mapped[str] = mapped_column(String, nullable=False)
    action              : Mapped[str] = mapped_column(String, nullable=False)
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.employee_id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )
    
    employee = relationship("Employee")