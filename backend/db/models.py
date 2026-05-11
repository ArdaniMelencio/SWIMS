# Base imports
from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

# Shared modules
from shared.types import *

# Dependencies
from sqlalchemy import Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column
from sqlalchemy.dialects.postgresql import INET, UUID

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
    
@dataclass
class StatusMixin:
    status : Mapped[str] = mapped_column(String, nullable=True)
    
### INVENTORY SYSTEM ###

@dataclass
class Supplier(StatusMixin, TimestampMixin, Base):
    __tablename__ = "supplier"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    name                : Mapped[str] = mapped_column(String(30), nullable=True)
    location            : Mapped[str] = mapped_column(String, nullable=False)

@dataclass
class Product(StatusMixin, TimestampMixin, Base):
    __tablename__ = "product"
    sku                 : Mapped[str] = mapped_column(String, primary_key=True)
    name                : Mapped[str] = mapped_column(String, nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)
    price               : Mapped[float] = mapped_column(Float, nullable=False)
    
@dataclass
class Permission(TimestampMixin, Base):
    __tablename__ = "permission"
    code                : Mapped[str] = mapped_column(String, primary_key=True)
    resource            : Mapped[str] = mapped_column(String, nullable=False)
    action              : Mapped[str] = mapped_column(String, nullable=False)
    category            : Mapped[str] = mapped_column(String, nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)

@dataclass
class Warehouse(StatusMixin, TimestampMixin, Base):
    __tablename__ = "warehouse"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    address             : Mapped[str] = mapped_column(String(100), nullable=False)
    contact             : Mapped[str] = mapped_column(String, nullable=True)
    
@dataclass
class Acknowledgement(TimestampMixin, Base):
    __tablename__ = "acknowledgement"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True)
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False)
    placed_order        : Mapped[str] = mapped_column(String, nullable=False)  
    
    employee = relationship("Employee")  

    
@dataclass
class Employee(StatusMixin, TimestampMixin, Base):
    __tablename__ = "employee"
    id                  : Mapped[str] = mapped_column(String, primary_key=True)
    role_id             : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "role.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    name                : Mapped[str] = mapped_column(String, nullable=False)
    contact             : Mapped[str] = mapped_column(String, nullable=False)
    email               : Mapped[str] = mapped_column(String, nullable=False)    
    pwd_hash            : Mapped[str] = mapped_column(String, nullable=False)
    last_login          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
@dataclass
class Role(TimestampMixin, Base):
    __tablename__ = "role"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    name                : Mapped[str] = mapped_column(String, nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=False)
    
@dataclass 
class RolePermission(TimestampMixin, Base):
    __tablename__ = "role_permission"
    role_id             : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "role.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True,
        primary_key=True
        )
    permission_code     : Mapped[str] = mapped_column(
        String, 
        ForeignKey(
            "permission.code",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True,
        primary_key=True
        )
    
    role = relationship("Role")
    permission = relationship("Permission")
    
@dataclass
class Inventory(TimestampMixin, Base):
    __tablename__ = "inventory"
    sku                 : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.sku",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        primary_key=True
    )
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True
    )

    system_count        : Mapped[int] = mapped_column(Integer, nullable=False)
    
    warehouse = relationship("Warehouse")
    product = relationship("Product")
    
    
@dataclass
class StockCount(TimestampMixin, Base):
    __tablename__ = "stock_count"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    inventory_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "inventory.sku",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    counted_quantity    : Mapped[int] = mapped_column(Integer, nullable=False)
    count_type          : Mapped[str] = mapped_column(String, nullable=False)

@dataclass
class StockIn(TimestampMixin, Base):
    __tablename__ = "stock_in"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    acknowledgement_id  : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "acknowledgement.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True)
    inventory_id        : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "inventory.sku",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True)
    quantity_received   : Mapped[int] = mapped_column(Integer, nullable=False)
    
    acknowledgement = relationship("Acknowledgement")
    inventory = relationship("Inventory")
    
@dataclass
class StockPull(TimestampMixin, Base):
    __tablename__ = "stock_pull"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    inventory_id        : Mapped[str] = mapped_column(
        String, 
        ForeignKey(
            "inventory.sku",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False)
    quantity_pulled     : Mapped[int] = mapped_column(Integer, nullable=False)
    
    inventory = relationship("Inventory")
    
    
@dataclass
class StockOut(TimestampMixin, Base):
    __tablename__ = "stock_out"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    inventory_id        : Mapped[str] = mapped_column(
        String, 
        ForeignKey(
            "inventory.sku",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False)
    quantity_out        : Mapped[int] = mapped_column(Integer, nullable=False)
    
    inventory = relationship("Inventory")
    
@dataclass
class AuditLog(TimestampMixin, Base):
    __tablename__ = "audit_log"
    id                  : Mapped[str] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4 )
    event_type          : Mapped[str] = mapped_column(String(50), nullable=False)
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False)
    employee_ip         : Mapped[str] = mapped_column(INET, nullable=True)
    employee_agent      : Mapped[str] = mapped_column(String, nullable=True)
    resource_type       : Mapped[str] = mapped_column(String, nullable=False)
    
### RTS SYSTEM ###

# Customer
# Order
# Platform
# RTS
