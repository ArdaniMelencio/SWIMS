import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, 
    QHBoxLayout, QVBoxLayout, QStackedWidget
)
from PySide6.QtGui import QIcon
from frontend.components import Sidebar, Topbar
from frontend.windows import LoginWindow
from frontend.utilities import load_style
from frontend.pages.dashboard import InventoryPage, RtsPage
from frontend.pages.inventory_operations import StockInPage, StockOutPage, StockPullPage
from frontend.pages.inventory_management import InventoryReportPage, ProductInventoryPage, StockMovementPage
from frontend.pages.rts_management import RTSRecordPage, RTSReportPage, RTSStatusPage

class MainWindow(QMainWindow):
    def __init__(self, current_user="admin"):
        super().__init__()
        
        # Capture the active employee session token
        self.current_user = current_user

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
        
        # Dynamically set the employee badge profile string on the Topbar layout if it supports it
        # (e.g., self.topbar.user_label.setText(f"Active User: {self.current_user}"))
        if hasattr(self.topbar, "set_user_profile"):
            self.topbar.set_user_profile(self.current_user)

        self.pages = QStackedWidget()
        self.pages.setObjectName("mainPages")

        right_column_layout = QVBoxLayout()
        right_column_layout.setContentsMargins(0, 0, 0, 0)
        right_column_layout.setSpacing(0)

        right_column_layout.addWidget(self.topbar)    
        right_column_layout.addWidget(self.pages, 1) 

        self.main_layout.addWidget(self.sidebar, 0)
        self.main_layout.addLayout(right_column_layout, 1)

        # PAGE INITIALIZATIONS
        self.inventory_page = InventoryPage()
        self.rts_page = RtsPage()
        self.inventory_report_page = InventoryReportPage()
        self.product_inventory_page = ProductInventoryPage()
        self.stock_movement_page = StockMovementPage()
        
        # Injecting the active tracking user directly into your modular form controllers
        self.stock_in_page = StockInPage(current_user=self.current_user)
        self.stock_out_page = StockOutPage()
        self.stock_pull_page = StockPullPage()
        
        self.rts_record_page = RTSRecordPage()
        self.rts_report_page = RTSReportPage()
        self.rts_status_page = RTSStatusPage()

        # STACK LAYOUT COMPILATION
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

    # Modified callback function to capture the empid string emitted by login.py
    def open_dashboard(empid):
        global main_win
        
        dashboard_stylesheet = load_style("main_style.qss")
        app.setStyleSheet(dashboard_stylesheet)
        
        # Pass the verified worker identity down into your main visual layouts
        main_win = MainWindow(current_user=empid)
        main_win.show()

    # Mount interface with dynamic success signals active
    login_win = LoginWindow(on_login_success=open_dashboard)
    login_win.show()

    sys.exit(app.exec())