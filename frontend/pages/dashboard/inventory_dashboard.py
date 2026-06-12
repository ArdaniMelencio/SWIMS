import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QLabel, QFrame, QComboBox
)
from frontend.utilities.style_loader import load_style

class DashboardCard(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("DashboardCard")

class PullStatCard(QFrame):
    def __init__(self, title, count):
        super().__init__()
        self.setObjectName("PullStatCard")
        
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        title_lbl = QLabel(title)
        title_lbl.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        title_lbl.setWordWrap(True)
        title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        count_lbl = QLabel(str(count))
        count_lbl.setFont(QFont("Arial", 28, QFont.Weight.Bold))
        count_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        unit_lbl = QLabel("Boxes")
        unit_lbl.setFont(QFont("Arial", 10))
        unit_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        layout.addWidget(title_lbl)
        layout.addWidget(count_lbl)
        layout.addWidget(unit_lbl)

class InventoryPage(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setObjectName("InventoryDashboardPage")
        self.resize(1000, 650)

        local_qss = load_style("inv_db_style.qss")
        self.setStyleSheet(local_qss)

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
        chart_title.setObjectName("SectionHeaderTitle")
        chart_title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        
        dropdown = QComboBox()
        dropdown.setObjectName("ChartFilterDropdown")
        dropdown.addItems(["Monthly", "Weekly", "Daily"])
        
        chart_header.addWidget(chart_title)
        chart_header.addStretch()
        chart_header.addWidget(dropdown)
        chart_layout.addLayout(chart_header)

        # Live Line Chart Layout (pyqtgraph)
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground('#1e1e1e')
        self.plot_widget.showGrid(x=False, y=True, alpha=0.1)
        self.setup_chart_data()
        chart_layout.addWidget(self.plot_widget)
        
        legends_btn = QComboBox()
        legends_btn.setObjectName("ChartLegendDropdown")
        legends_btn.addItem("Legends  ▼")
        legends_btn.setFixedWidth(120)
        chart_layout.addWidget(legends_btn)
        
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
        pull_title.setObjectName("SectionHeaderTitle")
        pull_title.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        pull_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pull_container_layout.addWidget(pull_title)
        
        grid_layout = QGridLayout()
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X"), 0, 0)
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X"), 0, 1)
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X"), 1, 0)
        grid_layout.addWidget(PullStatCard("Lorem Ipsum", "X"), 1, 1)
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
        days = [1, 2, 3, 4, 5, 6, 7]
        self.plot_widget.plot(days, [9000, 8900, 9200, 9000, 8800, 8500, 8300], pen=pg.mkPen('#d1c277', width=2), symbol='o', symbolSize=4)
        self.plot_widget.plot(days, [10000, 9900, 9500, 9100, 8500, 8300, 8000], pen=pg.mkPen('#785ef0', width=2), symbol='o', symbolSize=4)
        self.plot_widget.plot(days, [5000, 5000, 3000, 2900, 2700, 2500, 2000], pen=pg.mkPen('#fe6100', width=2), symbol='o', symbolSize=4)
        
        self.plot_widget.getAxis('left').setPen('#ffffff')
        self.plot_widget.getAxis('bottom').setPen('#ffffff')