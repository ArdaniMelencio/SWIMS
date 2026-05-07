# Base imports
from dataclasses import dataclass
from datetime import datetime

from sqlalchemy.util import hybridproperty

# Shared modules
from shared.types import *

# Dependencies
from sqlalchemy import Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column

Base = declarative_base()

class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=func.now(),
        server_onupdate=func.now(),
        nullable=True
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=func.now(),
        onupdate=func.now(),
        nullable=True
    )
    
class StatusMixin:
    status : Mapped[str] = mapped_column(String, nullable=True)

@dataclass
class Customer(TimestampMixin, Base):
    """ORM Class for Customers
    
    Definition:
     - The literal customer for each order produced within the inventory system
     - #Link to docs here later#
    """
     
    __tablename__ = "customer"
    customer_id         : Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_name       : Mapped[str] = mapped_column(String, nullable=False)
    customer_address    : Mapped[str] = mapped_column(String, nullable=False)
    contact_number      : Mapped[int] = mapped_column(Integer, nullable=False)
    
    order = relationship("Order", back_populates="customer")
    

@dataclass
class Employee(TimestampMixin, StatusMixin, Base):
    """ORM Class for Employees
    
    Definition:
     - # TO BE ADDED #
    """
    __tablename__ = "employee"
    employee_id         : Mapped[str] = mapped_column(String, primary_key=True)
    employee_name       : Mapped[str] = mapped_column(String, nullable=False)
    email               : Mapped[str] = mapped_column(String, nullable=False)
    number              : Mapped[int] = mapped_column(Integer, nullable=False)
    created_at          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    last_login          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    role_id             : Mapped[int] = mapped_column(Integer, nullable=False)
    
@dataclass
class Role(TimestampMixin, Base):
    """ORM Class for junction Role ID
    
    Definition:
     - # TO BE ADDED #
    """
    __tablename__ = "role"
    role_id             : Mapped[int] = mapped_column(Integer, primary_key=True)
    role_name           : Mapped[str] = mapped_column(String(20), nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)
    
    role_permission = relationship("RolePermission", back_populates="role")
    
@dataclass
class Permission(TimestampMixin, Base):
    """ORM Class for Permissions
    
    Definition:
     - # TO BE ADDED #
    """
       
    __tablename__ = "permission"
    permission_id       : Mapped[int] = mapped_column(Integer, primary_key=True)
    permission_name     : Mapped[str] = mapped_column(String(30), nullable=False)
    
    role_permission = relationship("RolePermission", back_populates="permission")

@dataclass
class RolePermission(TimestampMixin, Base):
    """ORM Class for Junction Table of Roles and Permissions
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "role_permission"
    
    role_id             : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "role.role_id",
            ondelete="RESTRICT"
        ),
        primary_key=True,
        nullable=False
    )
    permission_id       : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "permission.permission_id",
            ondelete="RESTRICT"
        ),
        primary_key=True,
        nullable=False
    )

    role = relationship("Role", back_populates="role_permission")
    permission = relationship("Permission", back_populates="role_permission")

@dataclass
class Product(TimestampMixin, StatusMixin, Base):
    """ORM Class for Customers
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "product"
    stock_keeping_unit  : Mapped[str] = mapped_column(String(30), primary_key=True)
    product_name        : Mapped[str] = mapped_column(String, nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)
    category            : Mapped[str] = mapped_column(String, nullable=False)
    unit_price          : Mapped[float] = mapped_column(Float, nullable=False)
    
@dataclass
class Warehouse(TimestampMixin, StatusMixin, Base):
    """ORM Class for Warehouses
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "warehouse"
    warehouse_id        : Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_address   : Mapped[str] = mapped_column(String(100), nullable=False) 
    total_capacity      : Mapped[int] = mapped_column(Integer, nullable=False)
    
    inventory = relationship("Inventory", back_populates="warehouse")
    
@dataclass
class Platform(TimestampMixin, StatusMixin, Base):
    """ORM Class for Platforms
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "platform"
    platform_id         : Mapped[int] = mapped_column(Integer, primary_key=True)
    platform_name       : Mapped[str] = mapped_column(String(20), nullable=False)
    commission_rate     : Mapped[float] = mapped_column(Float, nullable=False)
    
    
@dataclass
class BundleInstance(TimestampMixin, StatusMixin, Base):
    """ORM Class for Instances of Bundles
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "bundle_instance"
    bundle_id           : Mapped[int] = mapped_column(Integer, primary_key=True)
    bundle_name         : Mapped[str] = mapped_column(String(30), nullable=False)
    bundle_price        : Mapped[float] = mapped_column(Float, nullable=False)
    
@dataclass
class Supplier(TimestampMixin, Base):
    """ORM Class for Suppliers
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "supplier"
    supplier_id         : Mapped[int] = mapped_column(Integer, primary_key=True)
    location            : Mapped[str] = mapped_column(String, nullable=False)
    
@dataclass
class Inventory(TimestampMixin, StatusMixin, Base):
    """ORM Class for Inventories
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    
@dataclass
class Order(TimestampMixin, StatusMixin, Base):
    """ORM Class for Orders
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "order"
    order_id            : Mapped[int] = mapped_column(Integer, primary_key=True)
    platform_order_id   : Mapped[int] = mapped_column(String, nullable=True)
    shipping_fee        : Mapped[float] = mapped_column(Float, nullable=False)
    total_amount        : Mapped[float] = mapped_column(Float, nullable=False)
    order_date          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    platform_id         : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "platform.platform_id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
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


@dataclass
class OrderItem(TimestampMixin, Base):
    """ORM Class for junction table Order Item
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    
    
@dataclass
class ProductBundle(TimestampMixin, Base):
    """ORM Class for junction table Product Bundle
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    

@dataclass
class Batch(TimestampMixin, Base):
    """ORM Class for Batches
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    
    
@dataclass
class Acknowledgement(TimestampMixin, StatusMixin, Base):
    """ORM Class for junction table Acknowledgement
    
    Definition:
     - # TO BE ADDED #
    """
    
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

@dataclass
class Transaction(TimestampMixin, Base):
    """ORM Class for Transactions
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    
@dataclass
class StockCount(TimestampMixin, Base):
    """ORM Class for Stock counting
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    
    
@dataclass
class Fulfillment(TimestampMixin, StatusMixin, Base):
    """ORM Class for Fulfillments
    
    Definition:
     - # TO BE ADDED #
    """
    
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
    

@dataclass
class ReturnToSeller(TimestampMixin, StatusMixin, Base):
    """ORM Class for RTS table
    
    Definition:
     - # TO BE ADDED #
    """
    
    __tablename__ = "return_to_seller"
    rts_id              : Mapped[int] = mapped_column(Integer, primary_key=True)
    reason_of_return    : Mapped[str] = mapped_column(String(300), nullable=True)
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
    
@dataclass
class AuditLog(TimestampMixin, Base):
    """ORM Class for Audit logs
    
    Definition:
     - # TO BE ADDED #
    """
    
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