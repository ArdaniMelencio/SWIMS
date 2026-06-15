from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame
)
from PySide6.QtCharts import (
    QChart,
    QChartView,
    QBarSeries,
    QBarSet,
    QBarCategoryAxis,
    QValueAxis
)
from PySide6.QtCore import Qt
from PySide6.QtSvgWidgets import QSvgWidget


class RTSPage(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        # LEFT COLUMN
        left_column = QVBoxLayout()
        left_column.setSpacing(10)

        left_column.addWidget(self.create_total_rts_card(), 5)
        left_column.addWidget(self.create_rts_rate_card(), 6)

        # RIGHT COLUMN
        right_column = QVBoxLayout()
        right_column.addWidget(self.create_daily_rts_card())

        main_layout.addLayout(left_column, 3)
        main_layout.addLayout(right_column, 2)

    def create_total_rts_card(self):
        card = QFrame()
        card.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)

        title = QLabel("Total RTS Parcels")
        title.setAlignment(Qt.AlignCenter)

        stats_layout = QHBoxLayout()

        # Weekly
        weekly_card = QFrame()
        weekly_card.setFrameShape(QFrame.StyledPanel)

        weekly_layout = QVBoxLayout(weekly_card)
        weekly_layout.setContentsMargins(10, 10, 10, 10)

        weekly_title = QLabel("Weekly RTS Parcels")
        weekly_title.setAlignment(Qt.AlignCenter)
        weekly_title.setStyleSheet("""
            border-bottom: 1px solid gray;
            padding-bottom: 5px;
            font-weight: bold;
        """)

        weekly_icon = QSvgWidget("frontend/assets/rts_box.svg")
        weekly_icon.setFixedSize(100, 100)

        self.weekly_count = QLabel("0")
        self.weekly_count.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
        """)

        weekly_parcels = QLabel("parcels")

        text_layout = QVBoxLayout()
        text_layout.setSpacing(0)
        text_layout.addWidget(self.weekly_count)
        text_layout.addWidget(weekly_parcels)

        content_layout = QHBoxLayout()
        content_layout.setSpacing(8)

        content_layout.addStretch()
        content_layout.addWidget(weekly_icon)
        content_layout.addLayout(text_layout)
        content_layout.addStretch()

        weekly_layout.addWidget(weekly_title)
        weekly_layout.addLayout(content_layout)

        # Monthly
        monthly_card = QFrame()
        monthly_card.setFrameShape(QFrame.StyledPanel)

        monthly_layout = QVBoxLayout(monthly_card)
        monthly_layout.setContentsMargins(10, 10, 10, 10)

        monthly_title = QLabel("Monthly RTS Parcels")
        monthly_title.setAlignment(Qt.AlignCenter)
        monthly_title.setStyleSheet("""
            border-bottom: 1px solid gray;
            padding-bottom: 5px;
            font-weight: bold;
        """)

        monthly_icon = QSvgWidget("frontend/assets/rts_box.svg")
        monthly_icon.setFixedSize(100, 100)

        self.monthly_count = QLabel("0")
        self.monthly_count.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
        """)

        monthly_parcels = QLabel("parcels")

        monthly_text_layout = QVBoxLayout()
        monthly_text_layout.setSpacing(0)
        monthly_text_layout.addWidget(self.monthly_count)
        monthly_text_layout.addWidget(monthly_parcels)

        monthly_content_layout = QHBoxLayout()
        monthly_content_layout.setSpacing(8)

        monthly_content_layout.addStretch()
        monthly_content_layout.addWidget(monthly_icon)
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
        card.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(card)

        title = QLabel("RTS Rate Per Platform")
        title.setAlignment(Qt.AlignCenter)

        # Placeholder for graph
        chart = self.create_rts_bar_chart()

        layout.addWidget(title)
        layout.addWidget(chart)
        layout.addStretch()
        layout.addStretch()

        return card

    def create_rts_bar_chart(self):
        # Placeholder values
        bar_set = QBarSet("RTS Rate")
        bar_set.append([0, 0])

        series = QBarSeries()
        series.append(bar_set)

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("")

        # Platforms
        categories = []

        axis_x = QBarCategoryAxis()
        axis_x.append(categories)

        axis_y = QValueAxis()
        axis_y.setRange(0, 100)

        chart.addAxis(axis_x, Qt.AlignBottom)
        chart.addAxis(axis_y, Qt.AlignLeft)

        series.attachAxis(axis_x)
        series.attachAxis(axis_y)

        chart.legend().hide()

        chart_view = QChartView(chart)

        return chart_view

    def create_daily_rts_card(self):
        card = QFrame()
        card.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(card)

        title = QLabel("Daily RTS Parcels (Per Product)")
        title.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)
        
        # Placeholder
        products = [
            "-",
            "-",
            "-",
            "-"
        ]

        self.product_labels = []

        for product in products:
            row_layout = QHBoxLayout()

            # Product Box
            product_box = QFrame()
            product_box.setFrameShape(QFrame.StyledPanel)

            product_layout = QVBoxLayout(product_box)

            product_name = QLabel(product)
            product_name.setAlignment(Qt.AlignCenter)

            product_layout.addWidget(product_name)

            # Count Box
            count_box = QFrame()
            count_box.setFrameShape(QFrame.StyledPanel)
            count_box.setFixedWidth(60)

            count_layout = QVBoxLayout(count_box)

            product_count = QLabel("0")
            product_count.setAlignment(Qt.AlignCenter)

            self.product_labels.append(product_count)

            count_layout.addWidget(product_count)

            row_layout.addWidget(product_box, 4)
            row_layout.addWidget(count_box, 1)

            layout.addLayout(row_layout)

        return card
