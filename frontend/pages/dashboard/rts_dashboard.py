from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QSizePolicy
)
import pyqtgraph as pg
from PySide6.QtGui import QFontDatabase
from PySide6.QtCore import Qt
from PySide6.QtSvgWidgets import QSvgWidget
from frontend.utilities.style_loader import load_style

class RTSPage(QWidget):
    def __init__(self, services):
        super().__init__()

        self.services = services
        self.rtsdashboard_service = services.rts_dashboard

        self.setup_window()
        self.load_dashboard_data()
        self.load_resources()
        self.setup_layout()
        self.build_dashboard()

    def load_dashboard_data(self):
        self.rts_rate_data = self.rtsdashboard_service.rts_rate()
        self.daily_rts_data = self.rtsdashboard_service.daily_rts()
        self.weekly_rts_data = self.rtsdashboard_service.weekly_rts()
        self.monthly_rts_data = self.rtsdashboard_service.monthly_rts()

    def load_resources(self):
        QFontDatabase.addApplicationFont(
            "frontend/assets/fonts/Avant Garde Regular.ttf"
        )
        self.setStyleSheet(load_style("rts_db_style.qss"))

    def setup_window(self):
        self.setObjectName("RTSDashboardPage")

    def setup_layout(self):
        # MAIN
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(10)

        # LEFT COLUMN
        self.left_column = QVBoxLayout()
        self.left_column.setSpacing(10)

        # RIGHT COLUMN
        self.right_column = QVBoxLayout()

        self.main_layout.addLayout(self.left_column, 3)
        self.main_layout.addLayout(self.right_column, 2)

    def build_dashboard(self):
        self.left_column.addWidget(self.create_total_rts_card(), 5)
        self.left_column.addWidget(self.create_rts_rate_card(), 6)

        self.right_column.addWidget(self.create_daily_rts_card())

    def create_total_rts_card(self):
        card = QFrame()
        card.setObjectName("total_rts_card")
        card.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        title = QLabel("Total RTS Parcels")
        title.setObjectName("total_rts_title")
        title.setAlignment(Qt.AlignCenter)

        stats_layout = QHBoxLayout()

        # Weekly
        weekly_card = QFrame()
        weekly_card.setObjectName("weekly_stat_card")
        weekly_card.setFrameShape(QFrame.StyledPanel)

        weekly_layout = QVBoxLayout(weekly_card)
        weekly_layout.setContentsMargins(10, 10, 10, 10)

        weekly_title = QLabel("Weekly RTS Parcels")
        weekly_title.setAlignment(Qt.AlignCenter)
        weekly_title.setObjectName("weekly_stat_title")

        weekly_icon = QSvgWidget("frontend/assets/rts_box.svg")
        weekly_icon.setFixedSize(100, 100)
        weekly_icon.setObjectName("weekly_icon")

        self.weekly_count = QLabel("0")
        self.weekly_count.setObjectName("weekly_stat_count")
        self.weekly_count.setFixedWidth(120)
        self.weekly_count.setAlignment(Qt.AlignCenter)
        weekly_parcels = QLabel("parcels")
        weekly_parcels.setObjectName("weekly_stat_desc")
        weekly_parcels.setFixedWidth(120)
        weekly_parcels.setAlignment(Qt.AlignCenter)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(0)
        text_layout.addWidget(self.weekly_count)
        text_layout.addWidget(weekly_parcels)

        weekly_content_layout = QHBoxLayout()
        weekly_content_layout.setSpacing(8)

        weekly_content_layout.addStretch()
        weekly_content_layout.addWidget(weekly_icon)
        weekly_content_layout.addSpacing(16)
        weekly_content_layout.addLayout(text_layout)
        weekly_content_layout.addStretch()

        weekly_layout.addWidget(weekly_title)
        weekly_layout.addLayout(weekly_content_layout)

        # Monthly
        monthly_card = QFrame()
        monthly_card.setObjectName("monthly_stat_card")
        monthly_card.setFrameShape(QFrame.StyledPanel)

        monthly_layout = QVBoxLayout(monthly_card)
        monthly_layout.setContentsMargins(10, 10, 10, 10)

        monthly_title = QLabel("Monthly RTS Parcels")
        monthly_title.setAlignment(Qt.AlignCenter)
        monthly_title.setObjectName("monthly_stat_title")

        monthly_icon = QSvgWidget("frontend/assets/rts_box.svg")
        monthly_icon.setFixedSize(100, 100)
        monthly_icon.setObjectName("monthly_icon")

        self.monthly_count = QLabel("1000")
        self.monthly_count.setAlignment(Qt.AlignCenter)
        self.monthly_count.setFixedWidth(120)
        self.monthly_count.setObjectName("monthly_stat_count")

        monthly_parcels = QLabel("parcels")
        monthly_parcels.setObjectName("monthly_stat_desc")
        monthly_parcels.setFixedWidth(120)
        monthly_parcels.setAlignment(Qt.AlignCenter)

        monthly_text_layout = QVBoxLayout()
        monthly_text_layout.setSpacing(0)
        monthly_text_layout.addWidget(self.monthly_count)
        monthly_text_layout.addWidget(monthly_parcels)

        monthly_content_layout = QHBoxLayout()
        monthly_content_layout.setSpacing(8)

        monthly_content_layout.addStretch()
        monthly_content_layout.addWidget(monthly_icon)
        monthly_content_layout.addSpacing(16)
        monthly_content_layout.addLayout(monthly_text_layout)
        monthly_content_layout.addStretch()

        monthly_layout.addWidget(monthly_title)
        monthly_layout.addLayout(monthly_content_layout)

        stats_layout.addWidget(weekly_card)
        stats_layout.addWidget(monthly_card)

        layout.addWidget(title)
        layout.addSpacing(20)
        layout.addLayout(stats_layout)
        layout.addStretch()

        return card

    def create_rts_rate_card(self):
        card = QFrame()
        card.setObjectName("rts_rate_card")
        card.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(card)

        title = QLabel("RTS Rate Per Platform")
        title.setObjectName("rts_rate_title")
        title.setAlignment(Qt.AlignCenter)

        # Placeholder for graph
        chart = self.create_rts_bar_chart()

        layout.addWidget(title)
        layout.addWidget(chart)
        layout.addStretch()
        layout.addStretch()

        return card

    def create_rts_bar_chart(self):
        plot = pg.PlotWidget()

        # Data
        categories = list(self.rts_rate_data.keys())
        values = list(self.rts_rate_data.values())

        # Bar colors
        brushes = [
            pg.mkBrush("#F59300"),
            pg.mkBrush("#FF943D"),
            pg.mkBrush("#FFA86E"),
            pg.mkBrush("#FFC9A4"),
            pg.mkBrush("#FFA27D")
        ]

        bars = pg.BarGraphItem(
            x=list(range(len(values))),
            height=values,
            width=0.6,
            brushes=brushes[:len(values)]
        )

        plot.addItem(bars)

        # Category labels
        axis = plot.getAxis("bottom")
        axis.setTicks([
            [(i, category) for i, category in enumerate(categories)]
        ])

        # Styling
        plot.setBackground("#1e1e1e")

        plot.getAxis("bottom").setTextPen("#E9E9E9")
        plot.getAxis("left").setTextPen("#E9E9E9")

        plot.getAxis("bottom").setPen("#E9E9E9")
        plot.getAxis("left").setPen("#E9E9E9")

        plot.showGrid(x=False, y=False)

        # Optional cleanup
        plot.hideButtons()
        plot.setMenuEnabled(False)

        plot.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        return plot

    def create_daily_rts_card(self):
        card = QFrame()
        card.setObjectName("daily_rts_card")
        card.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(card)

        title = QLabel("Daily RTS Parcels (Per Product)")
        title.setObjectName("daily_rts_title")
        title.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)
        
        # Placeholder
        products = [
            "Tallow Cream",
            "Tallow Day Cream",
            "Hair Density Spray",
            "Tallow Cleanser"
        ]

        self.product_labels = []

        for product in products:
            row_layout = QHBoxLayout()

            # Product Box
            product_box = QFrame()
            product_box.setObjectName("product_box")
            product_box.setFrameShape(QFrame.StyledPanel)

            product_layout = QVBoxLayout(product_box)

            product_name = QLabel(product)
            product_name.setObjectName("product_name")
            product_name.setAlignment(Qt.AlignCenter)

            product_layout.addWidget(product_name)

            # Count Box
            count_box = QFrame()
            count_box.setObjectName("count_box")
            count_box.setFrameShape(QFrame.StyledPanel)
            count_box.setFixedWidth(100)

            count_layout = QVBoxLayout(count_box)

            product_count = QLabel("X")
            product_count.setObjectName("count_value")
            product_count.setAlignment(Qt.AlignCenter)

            self.product_labels.append(product_count)

            count_layout.addWidget(product_count)

            row_layout.addWidget(product_box, 4)
            row_layout.addWidget(count_box, 1)

            layout.addLayout(row_layout)

        return card
