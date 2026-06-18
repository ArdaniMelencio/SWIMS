from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QGridLayout,
    QLabel, QFrame
)


class AdminCard(QFrame):
    clicked = Signal()

    def __init__(self, title, description):
        super().__init__()

        self.setObjectName("adminCard")
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(150)

        card_layout = QVBoxLayout(self)
        card_layout.setContentsMargins(24, 20, 24, 20)
        card_layout.setSpacing(10)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("cardTitle")
        self.title_label.setAlignment(Qt.AlignLeft)
        self.title_label.setAttribute(Qt.WA_TransparentForMouseEvents)

        self.description_label = QLabel(description)
        self.description_label.setObjectName("cardDescription")
        self.description_label.setAlignment(Qt.AlignLeft)
        self.description_label.setWordWrap(True)
        self.description_label.setAttribute(Qt.WA_TransparentForMouseEvents)

        # These stretches center the text block vertically inside the card
        card_layout.addStretch()
        card_layout.addWidget(self.title_label)
        card_layout.addWidget(self.description_label)
        card_layout.addStretch()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.clicked.emit()

        super().mousePressEvent(event)


class AdminPage(QWidget):

    page_requested = Signal(str)

    def __init__(self, services=None):
        super().__init__()

        self.services = services

        self.setup_layout()
        self.apply_styles()

    def setup_layout(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(35, 30, 35, 30)
        main_layout.setSpacing(25)

        # Header
        header_layout = QVBoxLayout()
        header_layout.setSpacing(6)

        title = QLabel("Admin Panel")
        title.setObjectName("pageTitle")
        title.setAlignment(Qt.AlignLeft)

        subtitle = QLabel("Manage system records, products, warehouses, and audit logs.")
        subtitle.setObjectName("pageSubtitle")
        subtitle.setAlignment(Qt.AlignLeft)

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        main_layout.addLayout(header_layout)

        # Main panel
        panel = QFrame()
        panel.setObjectName("adminPanel")

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(25, 25, 25, 25)
        panel_layout.setSpacing(22)

        section_title = QLabel("System Management")
        section_title.setObjectName("sectionTitle")
        section_title.setAlignment(Qt.AlignLeft)

        panel_layout.addWidget(section_title)

        # Admin cards grid
        grid_layout = QGridLayout()
        grid_layout.setSpacing(18)

        self.employees_btn = AdminCard(
            "Employees",
            "Manage employee accounts, staff details, and assigned roles."
        )

        self.products_btn = AdminCard(
            "Products",
            "Add, update, and organize product records and item information."
        )

        self.warehouse_btn = AdminCard(
            "Warehouse",
            "Manage warehouse details, storage areas, and location records."
        )

        self.audit_logs_btn = AdminCard(
            "Audit Logs",
            "View system activity, user actions, and transaction history."
        )

        grid_layout.addWidget(self.employees_btn, 0, 0)
        grid_layout.addWidget(self.products_btn, 0, 1)
        grid_layout.addWidget(self.warehouse_btn, 1, 0)
        grid_layout.addWidget(self.audit_logs_btn, 1, 1)

        # Makes both columns equal width
        grid_layout.setColumnStretch(0, 1)
        grid_layout.setColumnStretch(1, 1)

        panel_layout.addLayout(grid_layout)

        main_layout.addWidget(panel)
        main_layout.addStretch()

        # Page routing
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

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #F4F4F4;
                font-family: Arial;
            }

            QLabel#pageTitle {
                color: #FFFFFF;
                font-size: 32px;
                font-weight: 800;
                background: transparent;
                border: none;
            }

            QLabel#pageSubtitle {
                color: #A8A8A8;
                font-size: 15px;
                font-weight: 400;
                background: transparent;
                border: none;
            }

            QFrame#adminPanel {
                background-color: #1A1A1A;
                border: 1px solid #2A2A2A;
                border-radius: 16px;
            }

            QLabel#sectionTitle {
                color: #FFD8A1;
                font-size: 21px;
                font-weight: 700;
                background: transparent;
                border: none;
            }

            QFrame#adminCard {
                background-color: #1E1E1E;
                border: 1px solid #2F2F2F;
                border-left: 5px solid #FDA528;
                border-radius: 12px;
            }

            QFrame#adminCard:hover {
                background-color: #242424;
                border: 1px solid #FDA528;
                border-left: 5px solid #FDA528;
            }

            QLabel#cardTitle {
                color: #FFFFFF;
                font-size: 25px;
                font-weight: 800;
                background: transparent;
                border: none;
            }

            QLabel#cardDescription {
                color: #A8A8A8;
                font-size: 14px;
                font-weight: 400;
                background: transparent;
                border: none;
            }
        """)