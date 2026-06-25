import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLayoutItem, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QLabel, QFrame, QComboBox, QPushButton, QMenu
)
from PySide6.QtGui import QFontDatabase, QPixmap, QColor, QIcon
from PySide6.QtSvgWidgets import QSvgWidget
from frontend.services.service_container import ServiceContainer
from frontend.utilities.style_loader import load_style

class DashboardCard(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("DashboardCard")

class PullStatCard(QFrame):
    def __init__(self, title, count, card_type):
        super().__init__()
        self.setObjectName(card_type)
        self.setFixedHeight(175)
        
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.title_lbl = QLabel(title)
        self.title_lbl.setWordWrap(True)
        self.title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_lbl.setObjectName("pull_stat_title")

        self.count_lbl = QLabel(str(count))
        self.count_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.count_lbl.setObjectName("pull_stat_count")

        self.unit_lbl = QLabel("Boxes")
        self.unit_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.unit_lbl.setObjectName("pull_stat_unit")
                
        layout.addWidget(self.title_lbl)
        layout.addWidget(self.count_lbl)
        layout.addWidget(self.unit_lbl)

class InventoryPage(QMainWindow):
    def __init__(self, services : ServiceContainer):
        super().__init__()

        self.services = services
        self.dashboard_service = services.inventory_dashboard

        self.load_dashboard_data()
        self.load_resources()
        self.setup_window()

        self.setup_layout()
        self.build_dashboard()

    def load_dashboard_data(self):
        self.lowest_stock_data = self.dashboard_service.lowest_stock()
        self.notifications_data = self.dashboard_service.notifications()
        self.stock_pull_data = self.dashboard_service.stock_pull()

        self.daily_chart_data = self.dashboard_service.stock_count_daily()
        self.weekly_chart_data = self.dashboard_service.stock_count_weekly()
        self.monthly_chart_data = self.dashboard_service.stock_count_monthly()

    def setup_window(self):
        self.setObjectName("InventoryDashboardPage")
        self.resize(1000, 650)

    def load_resources(self):
        QFontDatabase.addApplicationFont(
            "frontend/assets/fonts/Avant Garde Regular.ttf"
        )
        self.setStyleSheet(load_style("inv_db_style.qss"))

    def load_data(self):
        self.load_dashboard_data()

        self.update_chart(
            self.chart_dropdown.currentText()
        )
        self.refresh_low_stock()
        self.refresh_notifications()
        self.refresh_stock_pull()

    def setup_layout(self):
        main_widget = QWidget()
        main_widget.setObjectName("DashboardCentralWidget")
        self.setCentralWidget(main_widget)
        
        main_layout = QHBoxLayout(main_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        self.left_column = QVBoxLayout()
        self.right_column = QVBoxLayout()

        self.left_column.setSpacing(20)
        self.right_column.setSpacing(20)

        main_layout.addLayout(self.left_column, stretch=3)
        main_layout.addLayout(self.right_column, stretch=2)

    def create_stock_chart_card(self):
        chart_card = DashboardCard()
        chart_layout = QVBoxLayout(chart_card)
        
        chart_header = QHBoxLayout()
        chart_title = QLabel("Stock Count")
        chart_title.setObjectName("stock_count")
        
        dropdown = QComboBox()
        dropdown.setObjectName("ChartFilterDropdown")
        dropdown.addItems(["Monthly", "Weekly", "Daily"])
        dropdown.setMinimumWidth(20)
        dropdown.setMinimumHeight(25)

        dropdown.currentTextChanged.connect(self.update_chart)
        
        chart_header.addWidget(chart_title)
        chart_header.addStretch()
        chart_header.addWidget(dropdown, alignment=Qt.AlignmentFlag.AlignTop)
        chart_layout.addLayout(chart_header)

        # Live Line Chart Layout (pyqtgraph)
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground('#1e1e1e')
        self.plot_widget.hideButtons()
        self.plot_widget.showGrid(x=False, y=True, alpha=0.1)

        self.setup_chart_data()
        chart_layout.addWidget(self.plot_widget)
        
        self.plot_widget.setMouseEnabled(x=False, y=False)
    
        legends_btn = QPushButton("Legend")
        legends_btn.setObjectName("ChartLegendButton")
        legends_btn.setFixedWidth(90)

        menu = QMenu(legends_btn)

        colors = [
            "#9E5A00",
            "#FF9D4C",
            "#FF9800",
            "#FFDF51",
            "#FF5E00",
            "#FFEDD1",
        ]

        for i, product in enumerate(self.monthly_chart_data):
            pixmap = QPixmap(12, 12)
            pixmap.fill(QColor(colors[i % len(colors)]))

            action = menu.addAction(
                QIcon(pixmap),
                product["name"]
            )
            action.triggered.connect(lambda: None)
        legends_btn.setMenu(menu)
        
        chart_layout.addWidget(legends_btn)
        self.update_chart("Monthly")
        self.chart_dropdown = dropdown

        return chart_card

    def create_low_stock_card(self):
        low_stock_card = QFrame()
        low_stock_card.setObjectName("LowStockWarningCard")
        low_stock_layout = QVBoxLayout(low_stock_card)
        low_stock_layout.setSpacing(0)
        low_stock_layout.setContentsMargins(0, 0, 0, 0)
        
        low_stock_title = QLabel("Low Stock")
        low_stock_title.setObjectName("low_stock_title")
        low_stock_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        line = QFrame()
        line.setObjectName("low_stock_line")
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Plain)
        line.setFixedHeight(2)

        product, qty = self.get_lowest_stock()

        warning_widget = QWidget()
        warning_layout = QHBoxLayout(warning_widget)
        warning_layout.setContentsMargins(0, 0, 0, 0)
        warning_layout.setSpacing(6)

        warning_icon = QSvgWidget("frontend/assets/warning.svg")
        warning_icon.setFixedSize(50, 50)

        self.low_stock_label = QLabel(
            f"{product} has {qty} pieces remaining"
        )
        self.low_stock_label.setObjectName("low_stock_lbl")

        warning_layout.addWidget(warning_icon, alignment=Qt.AlignmentFlag.AlignBottom)
        warning_layout.addWidget(self.low_stock_label)
        warning_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        low_stock_layout.addWidget(low_stock_title)
        low_stock_layout.setSpacing(0)
        low_stock_layout.addWidget(line)
        low_stock_layout.addWidget(warning_widget)

        return low_stock_card
            
    def create_stock_pull_card(self):
        stock_pull_card = DashboardCard()
        stock_pull_card_layout = QVBoxLayout(stock_pull_card)
        
        pull_title = QLabel("Stock Pull (Per Day)")
        pull_title.setObjectName("stock_pull")
        pull_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        stock_pull_card_layout.addWidget(pull_title)
        
        grid_layout = QGridLayout()
        cards = [
            "first_card",
            "second_card",
            "third_card",
            "fourth_card"
        ]

        positions = [
            (0, 0),
            (0, 1),
            (1, 0),
            (1, 1)
        ]

        self.pull_cards = []

        for item, card_name, (row, col) in zip(
            self.stock_pull_data,
            cards,
            positions
        ):
            card = PullStatCard(
                item["name"],
                str(item["quantity"]),
                card_name
            )

            self.pull_cards.append(card)

            grid_layout.addWidget(card, row, col)
        stock_pull_card_layout.addLayout(grid_layout)

        return stock_pull_card

    def create_notifications_card(self):
        notif_card = DashboardCard()
        self.notif_layout = QVBoxLayout(notif_card)
        
        notif_title = QLabel("Notifications")
        notif_title.setObjectName("notif_title")
        self.notif_layout.addWidget(notif_title)

        ACTION_LABELS = {
            "stock_out": "stocked out",
            "stock_pull": "pulled",
            "stock_in": "stocked in",
            "return_to_seller": "returned to seller",
        }
        for empname, action, qty, product in self.action_done():
            label = ACTION_LABELS.get(action, action.replace("_", " "))
            message = f"<span style='font-weight:600'>{empname}</span> {label} {qty} of {product}"
            self.notif_layout.addWidget(self.create_alert_bar(message))
        
        self.notif_layout.addStretch()

        return notif_card
    
    def build_dashboard(self):
        # LEFT COLUMN 
        self.left_column.addWidget(self.create_stock_chart_card(), stretch=3)
        self.left_column.addWidget(self.create_low_stock_card(), stretch=1)

        # RIGHT COLUMN
        self.right_column.addWidget(self.create_stock_pull_card(), stretch=3)
        self.right_column.addWidget(self.create_notifications_card(), stretch=2)

    def get_lowest_stock(self):
        if not self.lowest_stock_data:
            return "No Product", 0

        lowest = self.lowest_stock_data

        return lowest["name"], lowest["system_count"]
    
    def action_done(self):
        if not self.notifications_data:
            return []

        action_map = {
            "stock_pull": "pulled",
            "stock_in": "received",
            "stock_out": "released",
        }

        return [
            (
                item.get("employee_name") or item.get("employee_id", ""),
                item.get("action", ""),
                item.get("quantity", 0),
                item.get("sku", "")
            )
            for item in self.notifications_data[:5]
        ]

    def create_alert_bar(self, text):
        bar = QFrame()
        bar.setObjectName("NotificationAlertBar")
        bar_layout = QHBoxLayout(bar)
        
        lbl = QLabel(f"🔔  {text}")
        lbl.setObjectName("NotificationAlertText")
        lbl.setWordWrap(True)
        
        bar_layout.addWidget(lbl)
        return bar

    def setup_chart_data(self):
        
        self.plot_widget.getAxis('left').setPen("#9B9B9B")
        self.plot_widget.getAxis('bottom').setPen("#9B9B9B")
    
    def update_chart(self, period):
        self.plot_widget.clear()

        if period == "Daily":
            categories = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
            products = self.daily_chart_data

        elif period == "Weekly":
            categories = ["Week 1", "Week 2", "Week 3", "Week 4"]
            products = self.weekly_chart_data

        else:
            categories = [
                "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
            ]
            products = self.monthly_chart_data

        ticks = [(i, label) for i, label in enumerate(categories)]
        self.plot_widget.getAxis("bottom").setTicks([ticks])

        colors = [
            "#9E5A00", 
            "#FF9D4C",  
            "#FF9800",  
            "#FFDF51",  
            "#FF5E00",  
            "#FFEDD1",  
        ]

        for i, product in enumerate(products):
            self.plot_widget.plot(
                list(range(len(product["values"]))),
                product["values"],
                pen=pg.mkPen(colors[i % len(colors)], width=3)
            )

    def refresh_low_stock(self):
        product, qty = self.get_lowest_stock()

        if qty > 0:
            self.low_stock_label.setText(
                f"{product} has {qty} pieces remaining"
            )

    def refresh_notifications(self):
        while self.notif_layout.count() > 1:
            item : QLayoutItem = self.notif_layout.takeAt(1) or QLayoutItem()

            if item.widget():
                item.widget().deleteLater() # pyright: ignore[reportOptionalMemberAccess]

        for empname, action, qty, sku in self.action_done():
            message = (
                f"<span style='font-weight:600'>{empname}</span> "
                f"{action} {qty} boxes of {sku}"
            )

            self.notif_layout.addWidget(
                self.create_alert_bar(message)
        )
        self.notif_layout.addStretch()

    def refresh_stock_pull(self):
        for card, item in zip(self.pull_cards, self.stock_pull_data):
            card.title_lbl.setText(item["name"])
            card.count_lbl.setText(str(item["quantity"]))