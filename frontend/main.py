import sys
from typing import ClassVar, Dict
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, 
    QHBoxLayout, QVBoxLayout, QStackedWidget
)
from PySide6.QtGui import QIcon
from PySide6.QtCore import QTimer

from frontend.core.session import Session, start_session
session = start_session()

    
def test():
    print("Hello")
from frontend.components import Sidebar, Topbar
from frontend.windows import LoginWindow
from frontend.utilities import load_style
from frontend.services import ServiceContainer
from frontend.pages.dashboard import InventoryPage, RTSPage
from frontend.pages.inventory_operations import StockInPage, StockOutPage, StockPullPage
from frontend.pages.inventory_management import InventoryReportPage, ProductInventoryPage, StockMovementPage
from frontend.pages.rts_management import RTSRecordPage, RTSReportPage, RTSStatusPage
from frontend.pages.admin_panel import AdminPage
from frontend.pages.admin_panel.admin_pages import (
    EmployeesPage,
    ProductsPage,
    WarehousePage,
    AuditLogsPage
)

class MainWindow(QMainWindow):
    def __init__(self, session: Session):
        super().__init__()
        self.session  = session        
        auth_refresher = QTimer(self)
        auth_refresher.timeout.connect(session.refresh_auth)
        auth_refresher.start(120_000)
        print(auth_refresher)
        self.services = ServiceContainer()

        self.setup_window()
        self.setup_ui()
        self.setup_pages()
        self.setup_connections()
        self.refresh_timer = QTimer(self)
        self.refresh_timer.timeout.connect(self.refresh_current_page)
        self.refresh_timer.start(30000)

    def setup_window(self):
        self.setWindowTitle("SWIMS - Zenith™")
        self.resize(1280, 720)
        self.setWindowIcon(QIcon("frontend/assets/logo.svg"))

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        self.main_layout = QHBoxLayout(central)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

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

    def setup_pages(self):
        page_classes : Dict[str, type]= {
            "inventory": InventoryPage,
            #"rts": RTSPage,
            "inventory_report": InventoryReportPage,
            "product_inventory": ProductInventoryPage,
            "stock_movement": StockMovementPage,
            "stock_in": StockInPage,
            "stock_out": StockOutPage,
            "stock_pull": StockPullPage,
            "rts_record": RTSRecordPage,
            #"rts_report": RTSReportPage,
            "rts_status": RTSStatusPage,
        }
        print(self.session.role)
        if self.session.role: # type: ignore
            page_classes.update({
                "admin": AdminPage,
                "employees": EmployeesPage,
                "admin_products": ProductsPage,
                "warehouse": WarehousePage,
                "audit_logs": AuditLogsPage,
            })

        self.page_map = {}

        for key, cls in page_classes.items():
            page = cls(services=self.services)

            setattr(self, f"{key}_page", page)

            self.page_map[key] = page
            self.pages.addWidget(page)

        self.page_titles = {
            "inventory": "INVENTORY",
            #"rts": "RTS",
            "inventory_report": "INVENTORY REPORT",
            "product_inventory": "PRODUCT INVENTORY",
            "stock_movement": "STOCK MOVEMENT",
            "stock_in": "STOCK IN",
            "stock_out": "STOCK OUT",
            "stock_pull": "STOCK PULL",
            "rts_record": "RTS RECORDS",
            #"rts_report": "RTS REPORTS",
            "rts_status": "RTS STATUS",
        }

        if session.role and :
            self.page_titles.update({
                "admin": "ADMIN PANEL",
                "employees": "ADMIN PANEL > EMPLOYEES",
                "admin_products": "ADMIN PANEL > PRODUCTS",
                "warehouse": "ADMIN PANEL > WAREHOUSE",
                "audit_logs": "ADMIN PANEL > SYSTEM AUDIT LOGS",
            })

        self.pages.setCurrentWidget(self.page_map["inventory"])
    
    def setup_connections(self):
        self.sidebar.page_requested.connect(self.switch_page)

        for page in self.page_map.values():
            if hasattr(page, "page_requested"):
                page.page_requested.connect(self.switch_page)

        self.topbar.logout_requested.connect(self.logout)

        self.page_map["rts_record"].record_added.connect(
            self.page_map["rts_status"].add_new_waybill_placeholder
        )

    def switch_page(self, page_name):
        page = self.page_map.get(page_name)

        if page:
            self.pages.setCurrentWidget(page)

            title = self.page_titles.get(page_name, page_name) or ""
            self.topbar.set_title(title)
    
    def logout(self):
        try:
            session.logout()
        except Exception as e:
            print(f"Logout failed: {e}")

        app = QApplication.instance()
        app.setStyleSheet(load_style("login_style.qss")) # type: ignore
        
        self.close()

        self.login_window = LoginWindow(
            on_login_success=self.open_dashboard_again
        )
        self.login_window.show()

    def open_dashboard_again(self):
        app = QApplication.instance()
        app.setStyleSheet(load_style("main_style.qss")) # type: ignore

        self.new_main_window = MainWindow(self.session)
        self.new_main_window.show()

    def refresh_current_page(self):
        current_page = self.pages.currentWidget()

        if hasattr(current_page, "load_data"):
            current_page.load_data() # pyright: ignore[reportAttributeAccessIssue]

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    
    from PySide6.QtGui import QFontDatabase

    font_id = QFontDatabase.addApplicationFont(
        "frontend/assets/fonts/Montserrat-Regular.ttf"
    )

    login_stylesheet = load_style("login_style.qss")
    app.setStyleSheet(login_stylesheet)

    def open_dashboard():
        global main_win
        
        

        dashboard_stylesheet = load_style("main_style.qss")
        app.setStyleSheet(dashboard_stylesheet)
        
        main_win = MainWindow(
            session=session,
        )
        main_win.show()

    login_win = LoginWindow(on_login_success=open_dashboard)
    login_win.show()

    sys.exit(app.exec())
    
