import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QTableWidget, QHeaderView, QAbstractItemView, QApplication
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

class RTSStatusPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("RTS Status Page")
        label.setAlignment(Qt.AlignCenter)

        layout.addWidget(label)
        
        # SEARCH BAR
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
        search_input.setPlaceholderText("Search Waybill, SKU, etc....")
        search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(search_input)
        control_layout.addWidget(search_container, stretch=4)
        
        layout.addLayout(control_layout)
        
        
        # FILTER BUTTON
        filter_btn = QPushButton("☰")
        filter_btn.setFixedWidth(80)
        filter_btn.setFixedHeight(38)
        
        filter_btn.setStyleSheet("""
            QPushButton {
                background-color: #fda528;  
                color: #121212;              
                border: none;
                border-radius: 5px;         
                font-size: 16px;             
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #ffb84d;   
            }
            QPushButton:pressed {
                background-color: #df8f13;   
            }
        """)
        
        control_layout.addWidget(filter_btn)
        layout.addLayout(control_layout)
        
        
        # TABLE
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Waybill", 
            "Reason of Return", 
            "Received Date", 
            "Call Date",
            "Status", 
            "Employee ID"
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
        layout.addWidget(self.table)
