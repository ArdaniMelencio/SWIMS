from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QPushButton, QLabel, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from frontend.style import GLOBAL_STYLE, SIDEBAR_STYLE
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SWIMS - Zenith™")
        self.resize(1280, 720)
        self.setWindowIcon(QIcon("frontend/assets/TEMP_ICON.ico")) # TODO: replace with SWIMS LOGO

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.active_menu = None

        # ---------------- SIDEBAR ----------------
        self.setStyleSheet(GLOBAL_STYLE + SIDEBAR_STYLE)
        sidebar_widget = QWidget()
        sidebar_widget.setObjectName("sidebar")

        sidebar = QVBoxLayout(sidebar_widget)
        sidebar.setContentsMargins(0, 0, 0, 0)
        sidebar.setSpacing(0)
        self.arrow_down = QIcon("frontend/assets/dropdown.svg")
        self.arrow_up = QIcon("frontend/assets/dropup.svg")

        self.swims_label = QLabel("SWIMS")
        self.swims_label.setObjectName("swims_label")
        sidebar.addWidget(self.swims_label)

        # - - - - DASHBOARD - - - -
        self.dashboard_btn = QPushButton("Dashboard")
        self.dashboard_btn.setIcon(self.arrow_down)
        sidebar.addWidget(self.dashboard_btn)

        # SUB-DASHBOARD
        self.sub_db_menu = QFrame()
        self.sub_db_layout = QVBoxLayout(self.sub_db_menu)

        self.inventory_btn = QPushButton("  —  Inventory")
        self.rts_btn = QPushButton("  —  RTS")

        self.sub_db_layout.addWidget(self.inventory_btn)
        self.sub_db_layout.addWidget(self.rts_btn)

        sidebar.addWidget(self.sub_db_menu)

        self.sub_db_menu.setVisible(False)
        self.dashboard_btn.clicked.connect(lambda: self.toggle_menu("db"))

        # - - - - INVENTORY OPERATION - - - -
        self.invOperation_btn = QPushButton("Inventory Operation")
        self.invOperation_btn.setIcon(self.arrow_down)
        sidebar.addWidget(self.invOperation_btn)

        # SUB-INVENTORY OPERATION
        self.sub_io_menu = QFrame()
        self.sub_io_layout = QVBoxLayout(self.sub_io_menu)

        self.sIn_btn = QPushButton("  —  Stock In")
        self.sOut_btn = QPushButton("  —  Stock Out")
        self.sPull_btn = QPushButton("  —  Stock Pull")

        self.sub_io_layout.addWidget(self.sIn_btn)
        self.sub_io_layout.addWidget(self.sOut_btn)
        self.sub_io_layout.addWidget(self.sPull_btn)

        sidebar.addWidget(self.sub_io_menu)

        self.sub_io_menu.setVisible(False)
        self.invOperation_btn.clicked.connect(lambda: self.toggle_menu("io"))

        # - - - - INVENTORY MANAGEMENT - - - -
        self.invManagement_btn = QPushButton("Inventory Management")
        self.invManagement_btn.setIcon(self.arrow_down)
        sidebar.addWidget(self.invManagement_btn)

        # SUB-INVENTORY MANAGEMENT
        self.sub_im_menu = QFrame()
        self.sub_im_layout = QVBoxLayout(self.sub_im_menu)

        self.stock_movement_btn = QPushButton("  —  Stock Movement")
        self.product_inventory_btn = QPushButton("  —  Product Inventory")
        self.inventory_report_btn = QPushButton("  —  Inventory Report")

        self.sub_im_layout.addWidget(self.stock_movement_btn)
        self.sub_im_layout.addWidget(self.product_inventory_btn)
        self.sub_im_layout.addWidget(self.inventory_report_btn)

        sidebar.addWidget(self.sub_im_menu)

        self.sub_im_menu.setVisible(False)
        self.invManagement_btn.clicked.connect(lambda: self.toggle_menu("im"))

        # - - - - INVENTORY MANAGEMENT - - - -
        self.rtsManagement_btn = QPushButton("RTS Management")
        self.rtsManagement_btn.setIcon(self.arrow_down)
        sidebar.addWidget(self.rtsManagement_btn)

        # SUB-INVENTORY MANAGEMENT
        self.sub_rtsM_menu = QFrame()
        self.sub_rtsM_layout = QVBoxLayout(self.sub_rtsM_menu)

        self.rts_record_btn = QPushButton("  —  RTS Record")
        self.rts_status_btn = QPushButton("  —  RTS Status")
        self.rts_report_btn = QPushButton("  —  RTS Report")

        self.sub_rtsM_layout.addWidget(self.rts_record_btn)
        self.sub_rtsM_layout.addWidget(self.rts_status_btn)
        self.sub_rtsM_layout.addWidget(self.rts_report_btn)

        sidebar.addWidget(self.sub_rtsM_menu)

        self.sub_rtsM_menu.setVisible(False)
        self.rtsManagement_btn.clicked.connect(lambda: self.toggle_menu("rts"))

        sidebar.addStretch()

        sidebar_widget.setFixedWidth(200)

        # ---------------- CONTENT ----------------
        self.content = QLabel("Welcome to Dashboard")
        self.content.setAlignment(Qt.AlignCenter)

        main_layout.addWidget(sidebar_widget)
        main_layout.addWidget(self.content)  

    def close_menu(self):
        self.sub_db_menu.setVisible(False)
        self.sub_io_menu.setVisible(False)
        self.sub_im_menu.setVisible(False)
        self.sub_rtsM_menu.setVisible(False)

    def toggle_menu(self, menu):
        mapping = {
            "db": (self.sub_db_menu, self.dashboard_btn),
            "io": (self.sub_io_menu, self.invOperation_btn),
            "im": (self.sub_im_menu, self.invManagement_btn),
            "rts": (self.sub_rtsM_menu, self.rtsManagement_btn)
        }

        if menu not in mapping:
            return

        is_open = mapping[menu][0].isVisible()

        self.close_menu()

        for key in mapping:
            mapping[key][1].setIcon(self.arrow_down)

        if is_open:
            self.active_menu = None
        else:
            mapping[menu][0].setVisible(True)
            mapping[menu][1].setIcon(self.arrow_up)
            self.active_menu = menu

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())