from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, 
    QLabel, QFrame
)
from PySide6.QtGui import QIcon
from PySide6.QtCore import Signal, Qt
from PySide6.QtSvgWidgets import QSvgWidget
from PySide6.QtCore import (
    QPropertyAnimation,
    QEasingCurve
)
from frontend.core.session import session

class Sidebar(QWidget):

    page_requested = Signal(str)

    def __init__(self):
        super().__init__()
        self.setObjectName("sidebar")
        self.setFixedWidth(200)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)

        self.arrow_down = QIcon("frontend/assets/dropdown.svg")
        self.arrow_up = QIcon("frontend/assets/dropup.svg")

        # ---------------- TITLE ----------------
        self.logo = QSvgWidget("frontend/assets/logotext.svg")
        self.logo.setFixedSize(150, 150)
        self.layout.addWidget(self.logo, alignment=Qt.AlignCenter)

        # ---------------- DASHBOARD ----------------
        self.dashboard_btn = QPushButton("Dashboard")
        self.dashboard_btn.setIcon(self.arrow_down)
        self.layout.addWidget(self.dashboard_btn)

        self.sub_db_menu = QFrame()
        self.sub_db_layout = QVBoxLayout(self.sub_db_menu)
        self.sub_db_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_db_layout.setSpacing(0)

        self.inventory_btn = QPushButton("  —  Inventory")
        #self.rts_btn = QPushButton("  —  RTS")

        self.sub_db_layout.addWidget(self.inventory_btn)
        self.inventory_btn.clicked.connect(lambda: self.navigate("inventory"))

        #self.sub_db_layout.addWidget(self.rts_btn)
        #self.rts_btn.clicked.connect(lambda: self.navigate("rts"))

        self.layout.addWidget(self.sub_db_menu)

        self.dashboard_btn.clicked.connect(lambda: self.toggle_menu("db"))

        # ---------------- INVENTORY OPERATION ----------------
        self.invOperation_btn = QPushButton("Inventory Operation")
        self.invOperation_btn.setIcon(self.arrow_down)
        self.layout.addWidget(self.invOperation_btn)

        self.sub_io_menu = QFrame()
        self.sub_io_layout = QVBoxLayout(self.sub_io_menu)
        self.sub_io_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_io_layout.setSpacing(0)

        self.sIn_btn = QPushButton("  —  Stock In")
        self.sOut_btn = QPushButton("  —  Stock Out")
        self.sPull_btn = QPushButton("  —  Stock Pull")

        self.sub_io_layout.addWidget(self.sIn_btn)
        self.sIn_btn.clicked.connect(lambda: self.navigate("stock_in"))
        self.sub_io_layout.addWidget(self.sOut_btn)
        self.sOut_btn.clicked.connect(lambda: self.navigate("stock_out"))
        self.sub_io_layout.addWidget(self.sPull_btn)
        self.sPull_btn.clicked.connect(lambda: self.navigate("stock_pull"))

        self.layout.addWidget(self.sub_io_menu)

        self.invOperation_btn.clicked.connect(lambda: self.toggle_menu("io"))

        # ---------------- INVENTORY MANAGEMENT ----------------
        self.invManagement_btn = QPushButton("Inventory Management")
        self.invManagement_btn.setIcon(self.arrow_down)
        self.layout.addWidget(self.invManagement_btn)

        self.sub_im_menu = QFrame()
        self.sub_im_layout = QVBoxLayout(self.sub_im_menu)
        self.sub_im_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_im_layout.setSpacing(0)

        self.stock_movement_btn = QPushButton("  —  Stock Movement")
        self.product_inventory_btn = QPushButton("  —  Product Inventory")
        self.inventory_report_btn = QPushButton("  —  Inventory Report")

        self.sub_im_layout.addWidget(self.stock_movement_btn)
        self.stock_movement_btn.clicked.connect(lambda: self.navigate("stock_movement"))
        self.sub_im_layout.addWidget(self.product_inventory_btn)
        self.product_inventory_btn.clicked.connect(lambda: self.navigate("product_inventory"))
        self.sub_im_layout.addWidget(self.inventory_report_btn)
        self.inventory_report_btn.clicked.connect(lambda: self.navigate("inventory_report"))

        self.layout.addWidget(self.sub_im_menu)

        self.invManagement_btn.clicked.connect(lambda: self.toggle_menu("im"))

        # - - - - - RTS MANAGEMENT - - - - -
        self.rtsManagement_btn = QPushButton("RTS Management")
        self.rtsManagement_btn.setIcon(self.arrow_down)
        self.layout.addWidget(self.rtsManagement_btn)

        self.sub_rtsM_menu = QFrame()
        self.sub_rtsM_layout = QVBoxLayout(self.sub_rtsM_menu)
        self.sub_rtsM_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_rtsM_layout.setSpacing(0)

        self.rts_record_btn = QPushButton("  —  RTS Record")
        self.rts_status_btn = QPushButton("  —  RTS Status")
        #self.rts_report_btn = QPushButton("  —  RTS Report")

        self.sub_rtsM_layout.addWidget(self.rts_record_btn)
        self.rts_record_btn.clicked.connect(lambda: self.navigate("rts_record"))

        self.sub_rtsM_layout.addWidget(self.rts_status_btn)
        self.rts_status_btn.clicked.connect(lambda: self.navigate("rts_status"))

        #self.sub_rtsM_layout.addWidget(self.rts_report_btn)
        #self.rts_report_btn.clicked.connect(lambda: self.navigate("rts_report"))

        self.layout.addWidget(self.sub_rtsM_menu)

        self.rtsManagement_btn.clicked.connect(lambda: self.toggle_menu("rts"))

        self.insert_admin_panel()

        self.layout.addStretch()

        self.active_menu = None

        self.animations = {}

        menus = [
            self.sub_db_menu,
            self.sub_io_menu,
            self.sub_im_menu,
            self.sub_rtsM_menu
        ]

        for menu in menus:
            menu.setMaximumHeight(0)

            animation = QPropertyAnimation(
                menu,
                b"maximumHeight"
            )
            animation.setDuration(250)
            animation.setEasingCurve(QEasingCurve.OutCubic)

            self.animations[menu] = animation

    def close_menu(self):
        menus = [
            self.sub_db_menu,
            self.sub_io_menu,
            self.sub_im_menu,
            self.sub_rtsM_menu
        ]

        for menu in menus:
            animation = self.animations[menu]

            animation.stop()
            animation.setStartValue(menu.maximumHeight())
            animation.setEndValue(0)
            animation.stop()
            animation.start()

    def toggle_menu(self, menu):
        mapping = {
            "db": (self.sub_db_menu, self.dashboard_btn),
            "io": (self.sub_io_menu, self.invOperation_btn),
            "im": (self.sub_im_menu, self.invManagement_btn),
            "rts": (self.sub_rtsM_menu, self.rtsManagement_btn)
        }

        if menu not in mapping:
            return

        target_menu, target_button = mapping[menu]

        is_open = target_menu.maximumHeight() > 0

        for _, button in mapping.values():
            button.setIcon(self.arrow_down)

        if is_open:
            animation = self.animations[target_menu]

            animation.stop()
            animation.setStartValue(target_menu.maximumHeight())
            animation.setEndValue(0)
            animation.start()

            self.active_menu = None
            return

        for m, _ in mapping.values():
            if m != target_menu:
                anim = self.animations[m]

                anim.stop()
                anim.setStartValue(m.maximumHeight())
                anim.setEndValue(0)
                anim.start()

        animation = self.animations[target_menu]

        animation.stop()
        animation.setStartValue(target_menu.maximumHeight())
        animation.setEndValue(
            target_menu.sizeHint().height()
        )
        animation.stop()
        animation.start()

        target_button.setIcon(self.arrow_up)
        self.active_menu = menu

    def navigate(self, page):
        self.page_requested.emit(page)

    def insert_admin_panel(self):
        if session.role and "admin" in session.role.lower():
            self.admin_btn = QPushButton("—  Admin Panel")
            self.layout.addWidget(self.admin_btn)

            self.admin_btn.clicked.connect(
                lambda: self.navigate("admin")
            )