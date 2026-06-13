import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, 
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog, 
    QComboBox, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem

class DispatchStockDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Dispatch Stock")
        self.setModal(True)
        
        # 1. OPTIMIZED GEOMETRY: Shaved height down to 430px to cleanly snap to the 3 form inputs
        self.setFixedSize(550, 430)
        
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(10, 10, 10, 10)

        wrapper = QWidget()
        wrapper.setStyleSheet("""
            QWidget {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                border-radius: 16px;
            }
        """)
        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 25)
        wrapper_layout.setSpacing(20)
        wrapper_layout.setAlignment(Qt.AlignTop)

        # 1. POP-OUT BRASS HEADER ROW (Styles match stock_in perfectly)
        header_bar = QLabel("Dispatch Stock")
        header_bar.setAlignment(Qt.AlignCenter)
        header_bar.setStyleSheet("""
            QLabel {
                background-color: #A38A53;
                color: #ffffff;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
                border-top-left-radius: 14px;
                border-top-right-radius: 14px;
                border-bottom-left-radius: 0px;
                border-bottom-right-radius: 0px;
                border: none;
            }
        """)
        wrapper_layout.addWidget(header_bar)

        # Form Fields Container Layout
        form_layout = QVBoxLayout()
        form_layout.setContentsMargins(25, 5, 25, 5)
        form_layout.setSpacing(15)

        input_css = """
            QLineEdit, QComboBox {
                background-color: #242424;
                border: 1px solid #3a3a3a;
                border-radius: 6px;
                color: #ffffff;
                padding: 8px 12px;
                font-size: 14px;
            }
            QLineEdit:focus, QComboBox:focus {
                border: 1px solid #fda528;
            }
            QComboBox::drop-down {
                border: none;
                padding-right: 10px;
            }
            QAbstractItemView {
                background-color: #242424;
                color: #ffffff;
                border: 1px solid #3a3a3a;
                selection-background-color: #A38A53;
            }
        """
        label_css = "QLabel { color: #E3E3E3; font-size: 14px; font-weight: bold; border: none; }"

        # Waybill Number Field
        waybill_label = QLabel("Waybill Number")
        waybill_label.setStyleSheet(label_css)
        self.waybill_input = QLineEdit()
        self.waybill_input.setPlaceholderText("Enter Waybill / Tracking Reference Number")
        self.waybill_input.setStyleSheet(input_css)
        form_layout.addWidget(waybill_label)
        form_layout.addWidget(self.waybill_input)

        # SKU Dropdown Field
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItems([
            "Choose Product SKU", "Tallow Hair Spray", "Tallow Facial Wash", 
            "Tallow Cream", "Tallow Sun Screen"
        ])
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # Quantity (per Product) Field
        qty_label = QLabel("Quantity (per Product)")
        qty_label.setStyleSheet(label_css)
        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Enter Individual Item Quantity Dispatched")
        self.qty_input.setStyleSheet(input_css)
        form_layout.addWidget(qty_label)
        form_layout.addWidget(self.qty_input)

        wrapper_layout.addLayout(form_layout)

        # 2. ACTION BUTTONS ROW (DISPATCH / CANCEL)
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 0, 25, 0)
        btn_layout.setSpacing(15)

        dispatch_btn = QPushButton("DISPATCH")
        dispatch_btn.setCursor(Qt.PointingHandCursor)
        dispatch_btn.setStyleSheet("""
            QPushButton {
                background-color: #fda528;
                color: #121212;
                font-weight: bold;
                font-size: 14px;
                padding: 10px;
                border-radius: 6px;
                border: none;
            }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        dispatch_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #e67e22;
                color: #ffffff;
                font-weight: bold;
                font-size: 14px;
                padding: 10px;
                border-radius: 6px;
                border: none;
            }
            QPushButton:hover { background-color: #f39c12; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(dispatch_btn)
        btn_layout.addWidget(cancel_btn)
        wrapper_layout.addLayout(btn_layout)
        dialog_layout.addWidget(wrapper)

    def validate_and_accept(self):
        """Mandates all fields are answered with data values before submitting."""
        waybill = self.waybill_input.text().strip()
        sku = self.sku_dropdown.currentText()
        qty = self.qty_input.text().strip()

        if not waybill or sku == "Choose Product SKU" or not qty:
            error_msg = QMessageBox(self)
            error_msg.setIcon(QMessageBox.Warning)
            error_msg.setWindowTitle("Incomplete Data")
            error_msg.setText("All input fields must be answered before saving.")
            error_msg.setStyleSheet("""
                QMessageBox { background-color: #1a1a1a; }
                QLabel { color: #ffffff; font-size: 14px; }
                QPushButton { background-color: #fda528; color: #121212; padding: 5px 15px; border-radius: 4px; }
            """)
            error_msg.exec()
            return

        self.accept()

    def get_form_data(self):
        return {
            "waybill": self.waybill_input.text().strip(),
            "sku": self.sku_dropdown.currentText(),
            "qty": self.qty_input.text().strip()
        }


class StockOutPage(QWidget):
    # Added core constructor to catch dynamic session user details from main.py
    def __init__(self, current_user="admin"):
        super().__init__()
        self.current_user = current_user
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 20, 30, 20)
        main_layout.setSpacing(20)

        # 1. CONTROL BAR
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
        
        # Connected the Dispatch Stock action button event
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
        action_btn.clicked.connect(self.handle_dispatch_popup)
        control_layout.addWidget(action_btn, stretch=1)
        main_layout.addLayout(control_layout)

        # 2. DATA TABLE VIEW
        self.table = QTableView()
        
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels([
            "Waybill Number", "SKU", "Quantity (per Product)", "Employee ID"
        ])
        self.table.setModel(self.table_model)
        
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(True)
        
        # Explicit height adjustment to spacing cells comfortably 
        self.table.verticalHeader().setDefaultSectionSize(48)
        
        self.table.setStyleSheet("""
            QTableView {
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

    def handle_dispatch_popup(self):
        """Instantiates custom modal dialog layout and inserts values upon successful validation."""
        dialog = DispatchStockDialog(self)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            # Formulates row array tracking inputs dynamically mixed with user context properties
            new_row_items = [
                QStandardItem(data["waybill"]),
                QStandardItem(data["sku"]),
                QStandardItem(data["qty"]),
                QStandardItem(self.current_user)
            ]
            self.table_model.appendRow(new_row_items)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = StockOutPage(current_user="EmpAdminTest")
    window.show()
    sys.exit(app.exec())