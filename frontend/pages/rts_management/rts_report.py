import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QComboBox, QListView, QApplication
)
from PySide6.QtCore import Qt

class RTSReportPage(QWidget):
    def __init__(self):
        super().__init__()

        # Main Page Canvas Layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(25)

        # TOP HEADER AREA 
        header_layout = QHBoxLayout()
        
        # Dropdown Selector
        self.combobox = QComboBox()
        self.combobox.setView(QListView())
        self.combobox.addItems(["Weekly Report", "Monthly Report", "Export All"])
        self.combobox.setFixedWidth(180)
        self.combobox.setFixedHeight(38)
        self.combobox.setStyleSheet("""
            QComboBox {
                background-color: rgb(34, 34, 34);
                color: rgb(230, 230, 230); 
                border: 1px solid rgb(244, 246, 252);
                border-radius: 5px;
                padding-left: 10px;
                font-size: 11pt;
            }
            QComboBox:hover {
                background-color: rgb(45, 45, 45);
            }
            QComboBox QAbstractItemView {
                background-color: rgb(40, 40, 40);
                color: rgb(244, 246, 252);
                selection-background-color: rgb(55, 55, 55);
                selection-color: white;
                border: 1px solid rgb(244, 246, 252);
                outline: 0;
                padding: 4px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                image: url(frontend/assets/dropdown.svg);
                width: 14px;
                height: 14px;
                padding-right: 12px;
            }
        """)
        header_layout.addWidget(self.combobox)
        
        # Pushes dropdown to the left margin seamlessly
        header_layout.addStretch()
        main_layout.addLayout(header_layout)

        # CARDS CONTAINER ROW 
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(30)
        cards_layout.setAlignment(Qt.AlignCenter)

        # 1. RTS Per Platform Card
        platform_card = self.create_metric_card(
            title_top="RTS PER",
            title_main="PLATFORM",
            metrics=[
                ("SHOPEE", "50"),
                ("SHOPIFY", "23"),
                ("LAZADA", "19"),
                ("TIKTOK", "5")
            ]
        )

        # 2. RTS Per Product Card
        product_card = self.create_metric_card(
            title_top="RTS PER",
            title_main="PRODUCT",
            metrics=[
                ("TALLOW CREAM", "35"),
                ("TALLOW DAY CREAM", "28"),
                ("TALLOW FACIAL WASH", "15"),
                ("HAIR DENSITY SPRAY", "19")
            ]
        )

        cards_layout.addWidget(platform_card)
        cards_layout.addWidget(product_card)
        
        main_layout.addLayout(cards_layout)
        main_layout.addStretch() # Pushes card layout neatly upward

    def create_metric_card(self, title_top, title_main, metrics):
        """Generates a standard sized card frame with noticeably oversized typography."""
        card = QWidget()
        # Returned to standard size so it fits perfectly on screen
        card.setFixedSize(480, 360) 
        card.setStyleSheet("background-color: #f9d37d; border-radius: 24px;")
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(30, 25, 30, 25)
        card_layout.setSpacing(2)

        # Header Titles
        title_container = QVBoxLayout()
        title_container.setSpacing(0)
        
        top_lbl = QLabel(title_top)
        top_lbl.setAlignment(Qt.AlignCenter)
        top_lbl.setStyleSheet("color: #444444; font-size: 15px; font-weight: bold; letter-spacing: 1px; background: transparent;")
        
        main_lbl = QLabel(title_main)
        main_lbl.setAlignment(Qt.AlignCenter)
        main_lbl.setStyleSheet("color: #111111; font-size: 42px; font-weight: 900; letter-spacing: 2px; background: transparent;")
        
        title_container.addWidget(top_lbl)
        title_container.addWidget(main_lbl)
        card_layout.addLayout(title_container)
        card_layout.addSpacing(20)

        # Metrics Layout
        grid_container = QVBoxLayout()
        grid_container.setSpacing(15) 

        for i in range(0, len(metrics), 2):
            row_layout = QHBoxLayout()
            row_layout.setSpacing(30)
            
            left_item = metrics[i]
            left_widget = self.create_individual_stat_block(left_item[0], left_item[1])
            row_layout.addWidget(left_widget, stretch=1)
            
            if i + 1 < len(metrics):
                right_item = metrics[i+1]
                right_widget = self.create_individual_stat_block(right_item[0], right_item[1])
                row_layout.addWidget(right_widget, stretch=1)
            else:
                row_layout.addStretch(1)

            grid_container.addLayout(row_layout)
            
        card_layout.addLayout(grid_container)
        card_layout.addStretch() 
        return card

    def create_individual_stat_block(self, name, score):
        """Helper to create stacked labels for sub-item metrics."""
        block = QWidget()
        block.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(block)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(2)

        name_lbl = QLabel(name)
        name_lbl.setAlignment(Qt.AlignCenter)
        name_lbl.setStyleSheet("color: #555555; font-size: 11px; font-weight: bold; background: transparent;")
        
        score_lbl = QLabel(score)
        score_lbl.setAlignment(Qt.AlignCenter)
        score_lbl.setStyleSheet("color: #111111; font-size: 30px; font-weight: bold; background: transparent;")

        layout.addWidget(name_lbl)
        layout.addWidget(score_lbl)
        return block

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QWidget()
    window.setStyleSheet("background-color: #121212;") 
    win_layout = QVBoxLayout(window)
    win_layout.addWidget(RTSReportPage())
    window.resize(1150, 600)
    window.show()
    sys.exit(app.exec())