import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, 
    QHBoxLayout, QVBoxLayout, QStackedWidget
)
from PySide6.QtGui import QIcon
from frontend.core.session import session
from frontend.components import Sidebar, Topbar
from frontend.windows import LoginWindow
from frontend.utilities import load_style
from frontend.pages.dashboard import InventoryPage, RTSPage
from frontend.pages.inventory_operations import StockInPage, StockOutPage, StockPullPage
from frontend.pages.inventory_management import InventoryReportPage, ProductInventoryPage, StockMovementPage
from frontend.pages.rts_management import RTSRecordPage, RTSReportPage, RTSStatusPage

class MainWindow(QMainWindow):
    def __init__(self, session, base_url, current_user=None):
        super().__init__()

        self.session = session
        self.base_url = base_url
        self.current_user = current_user

        self.setWindowTitle("SWIMS - Zenith™")
        self.resize(1280, 720)
        self.setWindowIcon(QIcon("frontend/assets/logo.svg")) 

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

        self.inventory_page = InventoryPage(
            session=self.session,
            base_url=self.base_url
        )
        self.rts_page = RTSPage()
        self.inventory_report_page = InventoryReportPage()
        self.product_inventory_page = ProductInventoryPage()
        self.stock_movement_page = StockMovementPage()
        
        self.stock_in_page = StockInPage(current_user=self.current_user)
        self.stock_out_page = StockOutPage(current_user=self.current_user)
        self.stock_pull_page = StockPullPage(current_user=self.current_user)
        self.rts_record_page = RTSRecordPage(current_user=self.current_user)
        self.rts_report_page = RTSReportPage()
        self.rts_status_page = RTSStatusPage(current_user=self.current_user)
        self.rts_record_page.record_added.connect(self.rts_status_page.add_new_waybill_placeholder)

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
        
        # if you want to change this you can do 
        #  |
        #  V
        # widget_list = [InventoryPage, RTSPage, InventoryReportPage, ProductInventoryPage, StockMovementPage, StockInPage, StockOutPage, StockPullPage, RTSRecordPage, RTSReportPage, RTSStatusPage]
        # self.page_map = {}
        # for i, widget in enumerate(["inventory", "rts", "inventory_report", "product_inventory", "stock_movement", "stock_in", "stock_out", "stock_pull", "rts_record", "rts_report", "rts_status"]):
        #     self.page_map[widget] = widget_list[i]()
        #   
        # this maps all Class Instance automatically and drops the list after use, storing only the dict and not the manual self.inventory_page etc. 
        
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

        self.page_titles = {
            "inventory": "INVENTORY",
            "rts": "RTS",
            "inventory_report": "INVENTORY REPORT",
            "product_inventory": "PRODUCT INVENTORY",
            "stock_movement": "STOCK MOVEMENT",
            "stock_in": "STOCK IN",
            "stock_out": "STOCK OUT",
            "stock_pull": "STOCK PULL",
            "rts_record": "RTS RECORDS",
            "rts_report": "RTS REPORTS",
            "rts_status": "RTS STATUS",
        }

        self.sidebar.page_requested.connect(self.switch_page)

        self.pages.setCurrentWidget(self.inventory_page)

    def switch_page(self, page_name):
        page = self.page_map.get(page_name)

        if page:
            self.pages.setCurrentWidget(page)

            title = self.page_titles.get(page_name, page_name)
            self.topbar.set_title(title)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    from PySide6.QtGui import QFontDatabase

    font_id = QFontDatabase.addApplicationFont(
        "frontend/assets/fonts/Montserrat-Regular.ttf"
    )

    login_stylesheet = load_style("login_style.qss")
    app.setStyleSheet(login_stylesheet)

    def open_dashboard(username):
        global main_win
        
        dashboard_stylesheet = load_style("main_style.qss")
        app.setStyleSheet(dashboard_stylesheet)
        
        main_win = MainWindow(
            current_user=username,
            session=session,
            base_url=session.base_url
        )
        main_win.show()

    login_win = LoginWindow(on_login_success=open_dashboard)
    login_win.show()

    sys.exit(app.exec())