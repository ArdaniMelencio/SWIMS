import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QTableWidget, QHeaderView, QAbstractItemView, QApplication
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

class StockOutPage(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 20, 30, 20)
        main_layout.setSpacing(20)

        # 1. HEADER ROW
        header_layout = QHBoxLayout()
        page_title = QLabel("Stock Out")
        page_title.setStyleSheet("""
            font-size: 24px; 
            font-weight: 900; 
            color: #E3E3E3;
            font-family: Montserrat, 'Segoe UI', sans-serif;
        """)
        header_layout.addWidget(page_title)
        header_layout.addStretch()
        main_layout.addLayout(header_layout)

        # 2. CONTROL BAR
        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)
        
        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                border: 1px solid #2a2a2a;
                border-left: 3px solid #FFD8A1;
                border-radius: 5px;
            }
        """)
        search_inner_layout = QHBoxLayout(search_container)
        search_inner_layout.setContentsMargins(10, 0, 10, 0)
        search_inner_layout.setSpacing(8)

        search_icon = QLabel()
        search_icon.setFixedSize(16, 16)
        pixmap = QPixmap("frontend/assets/search_icon.svg")
        if not pixmap.isNull():
            search_icon.setPixmap(pixmap.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        search_icon.setStyleSheet("border: none; background: transparent;")

        search_input = QLineEdit()
        search_input.setPlaceholderText("Search ID, SKU, etc....")
        search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(search_input)
        control_layout.addWidget(search_container, stretch=4)
        
        # Consistent dispatch button styling
        action_btn = QPushButton("- Dispatch Stock")
        action_btn.setCursor(Qt.PointingHandCursor)
        action_btn.setStyleSheet("""
            QPushButton {
                background-color: #fda528;
                color: #E3E3E3;
                border: none;
                padding: 10px 20px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: bold;
                font-family: Verdana, sans-serif;
            }
            QPushButton:hover { background-color: #FFB64F; }
            QPushButton:pressed { background-color: #1f1f1f; }
        """)
        control_layout.addWidget(action_btn, stretch=1)
        main_layout.addLayout(control_layout)

        # 3. DATA TABLE (Fixed typo and added explicit styling)
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Acknowledgement", "SKU", "Quantity (Box)", "Quantity per Box", "Employee ID"
        ])
        
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(True)
        self.table.setRowCount(0)
        
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #1e1e1e;
                border: 1px solid #2a2a2a;
                gridline-color: #2a2a2a;
                border-radius: 12px;
                color: #E3E3E3;
                font-size: 14px;
            }
            QHeaderView::section {
                background-color: #A38A53;
                color: #ffffff;
                padding: 12px;
                font-weight: bold;
                font-size: 14px;
                border: 1px solid #2a2a2a;
            }
            QHeaderView::section:horizontal:first { border-top-left-radius: 10px; }
            QHeaderView::section:horizontal:last { border-top-right-radius: 10px; }
        """)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        main_layout.addWidget(self.table)
