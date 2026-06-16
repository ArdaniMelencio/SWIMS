import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem

class DispatchStockDialog(QDialog):
    """
    Form dialog context window for processing asset tracking distribution assignments (Stock Out).
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        """Maps fixed boundaries and sets transparency tracking canvas properties."""
        self.setWindowTitle("Dispatch Stock")
        self.setModal(True)
        self.setFixedSize(550, 430)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def setup_ui(self):
        """Assembles internal framing wrappers cleanly."""
        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(10, 10, 10, 10)

        wrapper = QWidget()
        wrapper.setStyleSheet("""
            QWidget { background-color: #1a1a1a; border: 1px solid #2a2a2a; border-radius: 16px; }
        """)
        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 25)
        wrapper_layout.setSpacing(20)
        wrapper_layout.setAlignment(Qt.AlignTop)

        # Title Label Definition
        header_bar = QLabel("Dispatch Stock")
        header_bar.setAlignment(Qt.AlignCenter)
        header_bar.setStyleSheet("""
            QLabel {
                background-color: #A38A53; color: #ffffff; font-size: 18px; font-weight: bold;
                padding: 15px; border-top-left-radius: 14px; border-top-right-radius: 14px;
                border-bottom-left-radius: 0px; border-bottom-right-radius: 0px; border: none;
            }
        """)
        wrapper_layout.addWidget(header_bar)

        # Sub-Layout Builders
        form_layout = self.build_form_layout()
        wrapper_layout.addLayout(form_layout)

        btn_layout = self.build_button_layout()
        wrapper_layout.addLayout(btn_layout)

        dialog_layout.addWidget(wrapper)

    def build_form_layout(self):
        """Encapsulates input field properties and styles text headings."""
        form_layout = QVBoxLayout()
        form_layout.setContentsMargins(25, 5, 25, 5)
        form_layout.setSpacing(15)

        input_css = """
            QLineEdit, QComboBox {
                background-color: #242424; border: 1px solid #3a3a3a; border-radius: 6px;
                color: #ffffff; padding: 8px 12px; font-size: 14px;
            }
            QLineEdit:focus, QComboBox:focus { border: 1px solid #fda528; }
            QComboBox::drop-down { border: none; padding-right: 10px; }
            QAbstractItemView { background-color: #242424; color: #ffffff; border: 1px solid #3a3a3a; selection-background-color: #A38A53; }
        """
        label_css = "QLabel { color: #E3E3E3; font-size: 14px; font-weight: bold; border: none; }"

        # Waybill Element
        waybill_label = QLabel("Waybill Number")
        waybill_label.setStyleSheet(label_css)
        self.waybill_input = QLineEdit()
        self.waybill_input.setPlaceholderText("Enter Waybill / Tracking Reference Number")
        self.waybill_input.setStyleSheet(input_css)
        form_layout.addWidget(waybill_label)
        form_layout.addWidget(self.waybill_input)

        # SKU Element
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItems(["Choose Product SKU", "hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"])
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # Quantity Dispatched Element
        qty_label = QLabel("Quantity (per Product)")
        qty_label.setStyleSheet(label_css)
        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Enter Individual Item Quantity Dispatched")
        self.qty_input.setStyleSheet(input_css)
        form_layout.addWidget(qty_label)
        form_layout.addWidget(self.qty_input)

        return form_layout

    def build_button_layout(self):
        """Constructs action triggers for cancellation or save approval choices."""
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 0, 25, 0)
        btn_layout.setSpacing(15)

        dispatch_btn = QPushButton("DISPATCH")
        dispatch_btn.setCursor(Qt.PointingHandCursor)
        dispatch_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #121212; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        dispatch_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton { background-color: #e67e22; color: #ffffff; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(dispatch_btn)
        btn_layout.addWidget(cancel_btn)
        return btn_layout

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
                QMessageBox { background-color: #1a1a1a; } QLabel { color: #ffffff; font-size: 14px; }
                QPushButton { background-color: #fda528; color: #121212; padding: 5px 15px; border-radius: 4px; }
            """)
            error_msg.exec()
            return
        self.accept()

    def get_form_data(self):
        """Exposes raw text components outside the dialog space canvas."""
        return {
            "waybill": self.waybill_input.text().strip(),
            "sku": self.sku_dropdown.currentText(),
            "qty": self.qty_input.text().strip()
        }


class StockOutPage(QWidget):
    """Container workspace layout for tracking outbound fulfillment distribution rows."""
    def __init__(self, current_user="admin"):
        super().__init__()
        self.current_user = current_user
        self.setup_layouts()
        self.setup_table()

    def setup_layouts(self):
        """Builds standardized bounding paddings and initializes interactive filters."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 20, 30, 20)
        main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Search Bar Setup
        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget { background-color: #1e1e1e; border: 1px solid #2a2a2a; border-left: 3px solid #FFD8A1; border-radius: 5px; }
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

        # Outbound Dispatch Action Controller Setup
        action_btn = QPushButton("- Dispatch Stock")
        action_btn.setCursor(Qt.PointingHandCursor)
        action_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; } QPushButton:pressed { background-color: #1f1f1f; }
        """)
        action_btn.clicked.connect(self.handle_dispatch_popup)
        control_layout.addWidget(action_btn, stretch=1)

        main_layout.addLayout(control_layout)
        self.custom_page_layout = main_layout

    def setup_table(self):
        """Assembles specific horizontal item tracking matrix grids."""
        self.table = QTableView()
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Waybill Number", "SKU", "Quantity (per Product)", "Employee ID"])
        self.table.setModel(self.table_model)

        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setShowGrid(True)
        self.table.verticalHeader().setDefaultSectionSize(48)
        self.table.verticalHeader().setVisible(False)

        self.table.setStyleSheet("""
            QTableView { background-color: #1e1e1e; border: 1px solid #2a2a2a; gridline-color: #2a2a2a; border-radius: 12px; color: #E3E3E3; font-size: 14px; }
            QHeaderView::section { background-color: #A38A53; color: #ffffff; padding: 12px; font-weight: bold; font-size: 14px; border: 1px solid #2a2a2a; }
            QHeaderView::section:horizontal:first { border-top-left-radius: 10px; }
            QHeaderView::section:horizontal:last { border-top-right-radius: 10px; }
        """)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        
        # TODO: Backend Database Integration Hooks
        # values = [] # Run select engine scripts here to populate outbound table metrics on bootup

        self.custom_page_layout.addWidget(self.table)

    def handle_dispatch_popup(self):
        """Launches contextual popup frames and updates spreadsheet values on confirmation."""
        dialog = DispatchStockDialog(self)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            # TODO: Backend Database Integration Hooks
            # payload = {"waybill": data["waybill"], "sku": data["sku"], "qty": int(data["qty"]), "dispatcher": self.current_user}
            # requests.post("http://127.0.0.1:8000/system/inventory/stock-out", json=payload)
            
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