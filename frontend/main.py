from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, 
    QHBoxLayout, QVBoxLayout, QStackedWidget
)
from PySide6.QtGui import QIcon
from frontend.components.sidebar import Sidebar
from frontend.components.topbar import Topbar 
from frontend.windows.login import LoginWindow
from frontend.utilities.style_loader import load_style
from frontend.pages.dashboard.inventory_dashboard import InventoryPage
from frontend.pages.dashboard.rts_dashboard import RtsPage
from frontend.pages.inventory_operations.stock_in import StockInPage
from frontend.pages.inventory_operations.stock_out import StockOutPage
from frontend.pages.inventory_operations.stock_pull import StockPullPage
from frontend.pages.inventory_management.inventory_report import InventoryReportPage
from frontend.pages.inventory_management.product_inventory import ProductInventoryPage
from frontend.pages.inventory_management.stock_movement import StockMovementPage
from frontend.pages.rts_management.rts_record import RTSRecordPage
from frontend.pages.rts_management.rts_report import RTSReportPage
from frontend.pages.rts_management.rts_status import RTSStatusPage

import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SWIMS - Zenith™")
        self.resize(1280, 720)
        self.setWindowIcon(QIcon("frontend/assets/TEMP_ICON.ico")) # TODO: replace with SWIMS LOGO

        central = QWidget()
        self.setCentralWidget(central)

        self.main_layout = QHBoxLayout(central)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)  
        self.active_menu = None

        self.sidebar = Sidebar()
        self.sidebar.setObjectName("sidebar")

        self.topbar = Topbar()
        self.pages = QStackedWidget()
        self.pages.setObjectName("mainPages")

        right_column_layout = QVBoxLayout()
        right_column_layout.setContentsMargins(0, 0, 0, 0)
        right_column_layout.setSpacing(0)

        right_column_layout.addWidget(self.topbar)    
        right_column_layout.addWidget(self.pages, 1) 

        self.main_layout.addWidget(self.sidebar, 0)
        self.main_layout.addLayout(right_column_layout, 1)

        self.inventory_page = InventoryPage()
        self.rts_page = RtsPage()
        self.inventory_report_page = InventoryReportPage()
        self.product_inventory_page = ProductInventoryPage()
        self.stock_movement_page = StockMovementPage()
        self.stock_in_page = StockInPage()
        self.stock_out_page = StockOutPage()
        self.stock_pull_page = StockPullPage()
        self.rts_record_page = RTSRecordPage()
        self.rts_report_page = RTSReportPage()
        self.rts_status_page = RTSStatusPage()

        self.pages.addWidget(self.inventory_page)
        self.pages.addWidget(self.rts_page)
        self.pages.addWidget(self.inventory_report_page)
        self.pages.addWidget(self.product_inventory_page)
        self.pages.addWidget(self.stock_movement_page)
        self.pages.addWidget(self.stock_in_page)
        self.pages.addWidget(self.stock_out_page)
        self.pages.addWidget(self.stock_pull_page)
        self.pages.addWidget(self.rts_record_page)
        self.pages.addWidget(self.rts_report_page)
        self.pages.addWidget(self.rts_status_page)

        self.page_map = {
            "inventory": self.inventory_page,
            "rts": self.rts_page,
            "inventory_report": self.inventory_report_page,
            "product_inventory": self.product_inventory_page,
            "stock_movement": self.stock_movement_page,
            "stock_in": self.stock_in_page,
            "stock_out": self.stock_out_page,
            "stock_pull": self.stock_pull_page,
            "rts_record": self.rts_record_page,
            "rts_report": self.rts_report_page,
            "rts_status": self.rts_status_page,
        }

        self.sidebar.page_requested.connect(self.switch_page)

        self.pages.setCurrentWidget(self.inventory_page)
        self.topbar.set_title("Inventory Dashboard") 

    def switch_page(self, page_name):
        page = self.page_map.get(page_name)

        if page:
            self.pages.setCurrentWidget(page)
            
            clean_title = page_name.replace("_", " ").title()
            self.topbar.set_title(clean_title)
    
if __name__ == "__main__":
    app = QApplication(sys.argv)

    login_stylesheet = load_style("login_style.qss")
    app.setStyleSheet(login_stylesheet)

    def open_dashboard():
        global main_win
        
        dashboard_stylesheet = load_style("main_style.qss")
        app.setStyleSheet(dashboard_stylesheet)
        
        main_win = MainWindow()
        main_win.show()

    login_win = LoginWindow(on_login_success=open_dashboard)
    login_win.show()

    sys.exit(app.exec())