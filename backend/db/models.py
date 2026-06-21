"""
ORM Models list for SQLAlchemy
Contains 19 Base classes and 2 Mixins

Mixin - Timestamp, Status
Base  - Supplier, Product, Permission, Warehouse, Acknowledgement, Employee, Role, RolePermission, StockCount, StockIn, StockPull, StockOut, AuditLog, Customer, Order, ReturnToSeller
"""
from dataclasses    import dataclass
from datetime       import datetime
from uuid           import uuid4

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm                 import declarative_base, relationship, Mapped, mapped_column, synonym
from sqlalchemy                     import JSON, Integer, String, Float, DateTime, ForeignKey, func, null

### MIXIN ###

Base = declarative_base()

class TimestampMixin:
    """Timestamp class mixin to add to ORM
    
    Attributes
    ----------
     - created_at = DateTime system-generated
     - update_at  = DateTime system-generated"""
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=func.now(),
        server_onupdate=func.now(),
        nullable=True,
        index=True
        )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=func.now(),
        onupdate=func.now(),
        nullable=True,
        index=True
        )
    
@dataclass
class StatusMixin:
    """Status class mixin to add to ORM
    
    Attributes
    ----------
     - status = Activity state of record"""
    status : Mapped[str] = mapped_column(String, nullable=True, default="Active")
    
    
### INVENTORY SYSTEM ###

@dataclass
class Supplier(TimestampMixin, Base, StatusMixin):
    """
    Represents the supplier of manufactured products.
    
    Attributes
    ----------
     - name (str) : name or alias of supplier
     - location (str) : physical location of supplier (China, Japan, Poland)
    """
    __tablename__ = "supplier"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name                : Mapped[str] = mapped_column(String(30), nullable=True)
    location            : Mapped[str] = mapped_column(String, nullable=False)


@dataclass
class Product(TimestampMixin, Base, StatusMixin):
    """
    Represents a product that exists in the inventory.
    
    Attributes
    ----------
     - sku (str, PK) : stock keeping unit (SKU0002318, SKU28881990)
     - name (str) : human-readable name (eg. Tallow Cream)
     - description (str) : short description
     - price (float) : per-item price
    """
    __tablename__ = "product"
    sku                 : Mapped[str] = mapped_column(String, primary_key=True)
    name                : Mapped[str] = mapped_column(String, nullable=False)
    product_type        : Mapped[str] = mapped_column(String, nullable=True)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)
    price               : Mapped[float] = mapped_column(Float, nullable=False)
    
    id = synonym('sku')
    
    
@dataclass
class Permission(TimestampMixin, Base):
    """
    Represents a permission that a role can have.
    Each RolePermission can have a single Permission.
    
    Attributes
    ----------
     - code (str, PK) : complete permission code (system.employee.create, inventory.product.update)
     - resource (str) : resource to edit (employee, product)
     - action (str) : action to perform (create, read, update, delete)
     - category (str) : permission category (system, inventory)
    
    Relationships
    -------------
     - role_permission (RolePermission) : Role Permission which points to specific Permission
    """
    __tablename__ = "permission"
    code                : Mapped[str] = mapped_column(String, primary_key=True)
    resource            : Mapped[str] = mapped_column(String, nullable=False)
    action              : Mapped[str] = mapped_column(String, nullable=False)
    category            : Mapped[str] = mapped_column(String, nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=True)

    id = synonym('code')
    
    role_permission = relationship("RolePermission", back_populates="permission")


@dataclass
class Warehouse(TimestampMixin, Base, StatusMixin):
    """
    Represents the warehouse being tracked by the system
    
    Attributes
    ----------
     - address (str) : physical address of the warehouse (123 Rizal Street, Brgy. San Jose, Davao City, Davao del Sur, 8000 Philippines)
     - contact (str) : contact related to the warehouse (0939 823 9182 <- RANDOM NUMBER, DO NOT CALL)
    """
    __tablename__ = "warehouse"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True)
    address             : Mapped[str] = mapped_column(String(100), nullable=False)
    contact             : Mapped[str] = mapped_column(String, nullable=True)
    capacity            : Mapped[int] = mapped_column(Integer, nullable=False)
    
    
@dataclass
class Acknowledgement(TimestampMixin, Base):
    """
    Represents an acknowledgement processed by an employee
    
    An acknowledgement by a single employee, an employee can have multiple acknowledgements
    An acknowledgement can be performed in a warehouse, a warehouse can have multiple acknowledgements
    
    Attributes
    ----------
     - employee_id (str, FK) : employee who performed the acknowledgement (EMP001, ADMIN002)
     - warehouse_id (int, FK) : warehouse where the acknowledgement occurred
    """
    __tablename__ = "acknowledgement"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    employee_id         : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "employee.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False,
        index=True
        )
    warehouse_id        : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "warehouse.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    supplier_id         : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "supplier.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    
    employee = relationship("Employee")  
    warehouse = relationship("Warehouse")


@dataclass
class Employee(TimestampMixin, Base, StatusMixin):
    """
    Represents an employee within the warehouse
    
    An employee can have only one role, 
    While a role can point to multiple employees
    
    Attributes
    ----------
     - id (str, PK) : employee id (EMP001, EMP002, ADMIN001, STAFF010)
     - role_id (int, FK) : employee role, points to a role record
     - name (str) : full name (John Doe)
     - contact (str) : contact details (0923 842 7381)
     - email (str) : employee email (employee001@gmail.com)
     - pwd_hash (str) : hashed password generated for the employee (****)
     - last_login (datetime) : timestamp for employee's last login
        
    Relationships
    -------------
     - role (Role) : current role of the employee 
    """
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
    contact             : Mapped[str] = mapped_column(String, nullable=True, unique=True)
    email               : Mapped[str] = mapped_column(String, nullable=False, unique=True)    
    pwd_hash            : Mapped[str] = mapped_column(String, nullable=False)
    last_login          : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=True)
    
    role = relationship("Role")
    
    
@dataclass
class Role(TimestampMixin, Base):
    __tablename__ = "role"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name                : Mapped[str] = mapped_column(String, nullable=False)
    description         : Mapped[str] = mapped_column(String(300), nullable=False)
    
    role_permission = relationship("RolePermission", back_populates="role")
    
    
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
    
    role = relationship("Role", back_populates="role_permission")
    permission = relationship("Permission", back_populates="role_permission")
    
    id = synonym('role_id')
    
    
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
    
    id = synonym('sku')
    
    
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
    inventory_id        : Mapped[str] = mapped_column(
        String,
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
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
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
    
    sku = synonym("inventory_id")
    
    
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
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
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
        nullable=False
        )
    employee_ip         : Mapped[str] = mapped_column(String, nullable=True)
    employee_agent      : Mapped[str] = mapped_column(String, nullable=True)
    resource_type       : Mapped[str] = mapped_column(String, nullable=False)
    target_table        : Mapped[str] = mapped_column(String, nullable=False)
    target_id           : Mapped[str] = mapped_column(String, nullable=False)
    old_value           : Mapped[dict] = mapped_column(JSON, nullable=False)
    new_value           : Mapped[dict] = mapped_column(JSON, nullable=False)
    
    
### RTS SYSTEM ###

@dataclass
class Customer(TimestampMixin, Base):
    __tablename__ = "customer"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name                : Mapped[str] = mapped_column(String, nullable=False)
    contact             : Mapped[str] = mapped_column(String, nullable=False)


@dataclass
class Order(TimestampMixin, Base):
    __tablename__ = "order"
    waybill             : Mapped[str] = mapped_column(String, primary_key=True)
    courier             : Mapped[str] = mapped_column(String, nullable=False)
    platform            : Mapped[str] = mapped_column(String, nullable=False)
    sku                 : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "product.sku",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    quantity            : Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    id = synonym('waybill')

    
@dataclass
class ReturnToSeller(TimestampMixin, Base, StatusMixin):
    __tablename__ = "return_to_seller"
    id                  : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    customer_id         : Mapped[int] = mapped_column(
        Integer,
        ForeignKey(
            "customer.id",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    order_id            : Mapped[str] = mapped_column(
        String,
        ForeignKey(
            "order.waybill",
            ondelete="RESTRICT",
            onupdate="CASCADE"
        ),
        nullable=False
        )
    reason              : Mapped[str] = mapped_column(String, nullable=False)
    call_date           : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=True)
    received_date       : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=True)