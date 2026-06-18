from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout,
    QPushButton
)

class AdminPage(QWidget):

    page_requested = Signal(str)

    def __init__(self, services=None):
        super().__init__()

        self.services = services

        layout = QVBoxLayout(self)

        self.employees_btn = QPushButton("Employees")
        self.products_btn = QPushButton("Products")
        self.warehouse_btn = QPushButton("Warehouse")
        self.audit_logs_btn = QPushButton("Audit Logs")

        layout.addWidget(self.employees_btn)
        layout.addWidget(self.products_btn)
        layout.addWidget(self.warehouse_btn)
        layout.addWidget(self.audit_logs_btn)

        layout.addStretch()

        self.employees_btn.clicked.connect(
            lambda: self.page_requested.emit("employees")
        )

        self.products_btn.clicked.connect(
            lambda: self.page_requested.emit("admin_products")
        )

        self.warehouse_btn.clicked.connect(
            lambda: self.page_requested.emit("warehouse")
        )

        self.audit_logs_btn.clicked.connect(
            lambda: self.page_requested.emit("audit_logs")
        )