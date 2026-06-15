import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QLabel, QFrame, QComboBox, QPushButton, QMenu
)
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
    def __init__(self):
        super().__init__()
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
        
        low_stock_card = QFrame()
        low_stock_card.setObjectName("LowStockWarningCard")
        low_stock_layout = QVBoxLayout(low_stock_card)
        
        warn_title = QLabel("Low Stock")
        warn_title.setObjectName("LowStockTitle")
        warn_title.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        warn_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        warn_text = QLabel("⚠️  Lorem Ipsum")
        warn_text.setObjectName("LowStockAlertText")
        warn_text.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        warn_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        low_stock_layout.addWidget(warn_title)
        low_stock_layout.addWidget(warn_text)
        
        left_column.addWidget(low_stock_card, stretch=1)

        # ─── RIGHT COLUMN ─────────────────────────────────────────────────
        pull_container = DashboardCard()
        pull_container_layout = QVBoxLayout(pull_container)
        
        pull_title = QLabel("Stock Pull (Per Day)")
        pull_title.setObjectName("stock_pull")
        pull_title.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        pull_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pull_container_layout.addWidget(pull_title)
        
        grid_layout = QGridLayout()
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "first_card"), 0, 0)
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "second_card"), 0, 1)
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "third_card"), 1, 0)
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X", "fourth_card"), 1, 1)
        pull_container_layout.addLayout(grid_layout)
        
        right_column.addWidget(pull_container, stretch=3)

        notif_card = DashboardCard()
        notif_layout = QVBoxLayout(notif_card)
        
        notif_title = QLabel("Notifications")
        notif_title.setObjectName("SectionHeaderTitle")
        notif_title.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        notif_layout.addWidget(notif_title)
        
        notif_layout.addWidget(self.create_alert_bar("Lorem Ipsum"))
        notif_layout.addWidget(self.create_alert_bar("Lorem Ipsum"))
        notif_layout.addStretch()
        
        right_column.addWidget(notif_card, stretch=2)
        self.setStyleSheet(local_qss)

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