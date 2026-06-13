import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QTableWidget, QHeaderView, 
    QAbstractItemView, QApplication, QTableWidgetItem
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

class RTSStatusPage(QWidget):
    def __init__(self):
        super().__init__()

        # Mock variable representing the currently logged-in user session
        self.current_user_id = "Emp123"

        layout = QVBoxLayout(self)
        # Integrated the incoming team margin update cleanly here
        layout.setContentsMargins(20, 20, 20, 20)

        # SEARCH BAR & FILTER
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
        
        # TABLE WITH EMBEDDED INPUTS
        self.table = QTableWidget()
        self.table.setColumnCount(6) 
        self.table.setHorizontalHeaderLabels([
            "Waybill", 
            "Reason of Return", 
            "Received Date", 
            "Call Date", 
            "Status",
            "Employee ID"
        ])
        
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(True)
        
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
            QLineEdit {
                background-color: #555555;
                color: #ffffff;
                border: 1px solid #666666;
                border-radius: 4px;
                padding: 4px 8px;
                font-size: 13px;
            }
            QLineEdit::placeholder {
                color: #aaaaaa;
            }
        """)
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        
        # Set up row 0 for input form
        self.table.setRowCount(1)
        self.table.setRowHeight(0, 45) 
        
        # 1. Waybill Column: Empty and completely disabled (comes from RTS Record page)
        blank_waybill_item = QTableWidgetItem("")
        blank_waybill_item.setFlags(Qt.NoItemFlags) 
        self.table.setItem(0, 0, blank_waybill_item)
        
        # Form Row Input Widgets
        self.input_reason = QLineEdit()
        self.input_reason.setPlaceholderText("Enter reason of ...")
        
        self.input_received_date = QLineEdit()
        self.input_received_date.setPlaceholderText("Enter date of re...")
        
        self.input_call_date = QLineEdit()
        self.input_call_date.setPlaceholderText("Enter date of ca...")
        
        self.input_status = QLineEdit()
        self.input_status.setPlaceholderText("Enter status")
        
        # Clean, Non-editable Employee ID container widget
        emp_container = QWidget()
        emp_container.setStyleSheet("background-color: transparent; border: none;")
        emp_layout = QHBoxLayout(emp_container)
        emp_layout.setContentsMargins(0, 0, 0, 0)
        
        self.emp_label = QLabel(self.current_user_id)
        self.emp_label.setAlignment(Qt.AlignCenter)
        self.emp_label.setStyleSheet("color: #ffffff; font-size: 14px; font-weight: normal;")
        emp_layout.addWidget(self.emp_label)
        
        # Inject widgets into the first row form fields
        self.table.setCellWidget(0, 1, self.input_reason)
        self.table.setCellWidget(0, 2, self.input_received_date)
        self.table.setCellWidget(0, 3, self.input_call_date)
        self.table.setCellWidget(0, 4, self.input_status)
        self.table.setCellWidget(0, 5, emp_container)
        
        layout.addWidget(self.table)

        # Connect returnPressed keys to dynamically process changes
        self.input_reason.returnPressed.connect(self.add_record_from_inputs)
        self.input_received_date.returnPressed.connect(self.add_record_from_inputs)
        self.input_call_date.returnPressed.connect(self.add_record_from_inputs)
        self.input_status.returnPressed.connect(self.add_record_from_inputs)

    def add_record_from_inputs(self):
        """Grabs text from inputs and appends a new read-only row below the input row."""
        reason = self.input_reason.text().strip()
        rec_date = self.input_received_date.text().strip()
        call_date = self.input_call_date.text().strip()
        status = self.input_status.text().strip()
        
        if reason and rec_date and call_date and status:
            self.table.insertRow(1)
            
            # This would dynamically grab the active waybill from your global system selection
            assigned_waybill = "AB123CD00112" 
            
            data = [assigned_waybill, reason, rec_date, call_date, status, self.current_user_id]
            for col, text in enumerate(data):
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignCenter)
                item.setFlags(Qt.ItemIsSelectable | Qt.ItemIsEnabled)
                self.table.setItem(1, col, item)
                
            # Clean text inputs
            self.input_reason.clear()
            self.input_received_date.clear()
            self.input_call_date.clear()
            self.input_status.clear()
            
            # Refocus cursor back to the first active field
            self.input_reason.setFocus()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RTSStatusPage()
    window.resize(1000, 500)
    window.show()
    sys.exit(app.exec())