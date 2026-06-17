import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QLabel, QFrame, QComboBox, QPushButton, QMenu
)
from frontend.services.invdashboard_service import InventoryDashboardService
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
        
        title_lbl = QLabel(title)
        title_lbl.setWordWrap(True)
        title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_lbl.setObjectName("pull_stat_title")
        
        count_lbl = QLabel(str(count))
        count_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        count_lbl.setObjectName("pull_stat_count")
        
        unit_lbl = QLabel("Boxes")
        unit_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        unit_lbl.setObjectName("pull_stat_unit")
        
        layout.addWidget(title_lbl)
        layout.addWidget(count_lbl)
        layout.addWidget(unit_lbl)

class InventoryPage(QMainWindow):
    def __init__(self, session, base_url):
        super().__init__()

        self.session = session
        self.base_url = base_url

        self.dashboard_service = InventoryDashboardService(
            session=self.session,
            base_url=self.base_url
        )

        self.setObjectName("InventoryDashboardPage")
        self.resize(1000, 650)

        local_qss = load_style("inv_db_style.qss")
        from PySide6.QtGui import QFontDatabase

        font_id = QFontDatabase.addApplicationFont(
            "frontend/assets/fonts/Avant Garde Regular.ttf"
        )

        main_widget = QWidget()
        main_widget.setObjectName("DashboardCentralWidget")
        self.setCentralWidget(main_widget)
        
        main_layout = QHBoxLayout(main_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        left_column = QVBoxLayout()
        right_column = QVBoxLayout()
        left_column.setSpacing(20)
        right_column.setSpacing(20)
        
        main_layout.addLayout(left_column, stretch=3)
        main_layout.addLayout(right_column, stretch=2)

        # ─── LEFT COLUMN ──────────────────────────────────────────────────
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

        for text in ["Tallow Cream", "Tallow Facial Wash", "Tallow Day Cream", "Hair Density Spray"]:
            action = menu.addAction(text)
            action.setEnabled(False)
        legends_btn.setMenu(menu)
        
        chart_layout.addWidget(legends_btn)
        self.update_chart("Monthly")
        
        left_column.addWidget(chart_card, stretch=3)
        
        # --------- BOTTOM-LEFT -----------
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

        product, qty = self.remaining_stock()

        low_stock_lbl = QLabel(f"⚠️  {product} has {qty} pieces remaining")
        low_stock_lbl.setObjectName("low_stock_lbl")
        low_stock_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        low_stock_layout.addWidget(low_stock_title)
        low_stock_layout.setSpacing(0)
        low_stock_layout.addWidget(line)
        low_stock_layout.addWidget(low_stock_lbl)
        
        left_column.addWidget(low_stock_card, stretch=1)

        # ─── RIGHT COLUMN ─────────────────────────────────────────────────
        pull_container = DashboardCard()
        pull_container_layout = QVBoxLayout(pull_container)
        
        pull_title = QLabel("Stock Pull (Per Day)")
        pull_title.setObjectName("stock_pull")
        pull_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pull_container_layout.addWidget(pull_title)
        
        grid_layout = QGridLayout()
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "first_card"), 0, 0) # TODO: Insert from db
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "second_card"), 0, 1) # TODO: Insert from db
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "third_card"), 1, 0) # TODO: Insert from db
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "fourth_card"), 1, 1) # TODO: Insert from db
        pull_container_layout.addLayout(grid_layout)
        
        right_column.addWidget(pull_container, stretch=3)

        notif_card = DashboardCard()
        notif_layout = QVBoxLayout(notif_card)
        
        notif_title = QLabel("Notifications")
        notif_title.setObjectName("notif_title")
        notif_layout.addWidget(notif_title)

        for empname, action, qty, product in self.action_done():
            message = f"{empname} {action} {qty} boxes of {product}"
            notif_layout.addWidget(self.create_alert_bar(message))
        
        notif_layout.addStretch()
        
        right_column.addWidget(notif_card, stretch=2)
        self.setStyleSheet(local_qss)


    def remaining_stock(self):
        try:
            data = self.dashboard_service.remaining_stock()
            print("Remaining Stock Response:", data)

            return data["product"], data["qty"]

        except Exception as e:
            print("ERROR:", e)
            return "No Product", 0
    
    def action_done(self):   # TODO: Fetch data from db
        empname = ""
        action = ""
        qty = 0
        product = ""
        # empname, action, qty, product
        return [
            ("John", "pulled", 5, "Tallow Cream"),
            ("Jane", "added", 2, "Hair Density Spray"),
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
            values = [] # TODO: Insert from db

        elif period == "Weekly":
            categories = [str(i) for i in range(1, 32)]
            values = [] # TODO: Insert from db

        else:  # Monthly
            categories = [
                "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
            ]
            values = [] # TODO: Insert from db

        ticks = [(i, label) for i, label in enumerate(categories)]

        self.plot_widget.getAxis("bottom").setTicks([ticks])

        self.plot_widget.setXRange(-0.5, len(categories) - 0.5)

        if values:
            x = list(range(len(values)))
            self.plot_widget.plot(x, values, pen="w")
