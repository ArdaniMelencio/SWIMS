import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, QRegularExpression
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QRegularExpressionValidator, QColor

class AddStockDialog(QDialog):
    """
    Modal Dialog form for recording new inventory allocations (Stock In).
    
    Validates user entry constraints (alphanumeric requirements, positive integer limits)
    and formats visual structures with clean layout styling metrics.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        """Initializes geometry borders and translucent flags for styling match."""
        self.setWindowTitle("Add Stocks")
        self.setModal(True)
        self.setFixedSize(550, 520)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def setup_ui(self):
        """Main interface routing layout orchestrator."""
        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(10, 10, 10, 10)
        
        wrapper = QWidget()
        wrapper.setStyleSheet("""
            QWidget { background-color: #1a1a1a; border: 1px solid #2a2a2a; border-radius: 16px; }
        """)
        
        # Soft ambient depth drop shadow initialization
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 180))
        wrapper.setGraphicsEffect(shadow)

        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 25)
        wrapper_layout.setSpacing(20)

        # Header Bar Styling
        header_bar = QLabel("Add Stocks")
        header_bar.setAlignment(Qt.AlignCenter)
        header_bar.setStyleSheet("""
            QLabel {
                background-color: #A38A53; color: #ffffff; font-size: 18px; font-weight: bold;
                padding: 15px; border-top-left-radius: 14px; border-top-right-radius: 14px;
                border-bottom-left-radius: 0px; border-bottom-right-radius: 0px; border: none;
            }
        """)
        wrapper_layout.addWidget(header_bar)

        # Form Building
        form_layout = self.build_form_layout()
        wrapper_layout.addLayout(form_layout)

        # Button Management Layout
        btn_layout = self.build_button_layout()
        wrapper_layout.addLayout(btn_layout)

        dialog_layout.addWidget(wrapper)

    def build_form_layout(self):
        """Constructs entry data components and applies strict input formatting constraints."""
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

        # 1. Acknowledgement Element (Alphanumeric constraint)
        ack_label = QLabel("Acknowledgement")
        ack_label.setStyleSheet(label_css)
        self.ack_input = QLineEdit()
        self.ack_input.setPlaceholderText("Enter Acknowledgement Receipt")
        self.ack_input.setStyleSheet(input_css)
        
        # Regex: Allows letters, numbers, hyphens, and spaces only
        alphanumeric_regex = QRegularExpression(r"^[a-zA-Z0-9\s\-]*$")
        self.ack_input.setValidator(QRegularExpressionValidator(alphanumeric_regex, self))
        
        form_layout.addWidget(ack_label)
        form_layout.addWidget(self.ack_input)

        # 2. SKU Element
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItems(["Choose Product SKU", "hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"])
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # Positive Numeric Constraint (Locks values starting from 1 to avoid zeros or negatives)
        positive_int_validator = QIntValidator(1, 999999, self)

        # 3. Master Box Quantity Element (Positive Numeric)
        qty_box_label = QLabel("Quantity (Box)")
        qty_box_label.setStyleSheet(label_css)
        self.qty_box_input = QLineEdit()
        self.qty_box_input.setPlaceholderText("Enter Box Quantity")
        self.qty_box_input.setStyleSheet(input_css)
        self.qty_box_input.setValidator(positive_int_validator)
        form_layout.addWidget(qty_box_label)
        form_layout.addWidget(self.qty_box_input)

        # 4. Unit Capacity Count Element (Positive Numeric)
        qty_per_label = QLabel("Quantity per Box")
        qty_per_label.setStyleSheet(label_css)
        self.qty_per_input = QLineEdit()
        self.qty_per_input.setPlaceholderText("Enter Quantity in Box")
        self.qty_per_input.setStyleSheet(input_css)
        self.qty_per_input.setValidator(positive_int_validator)
        form_layout.addWidget(qty_per_label)
        form_layout.addWidget(self.qty_per_input)

        return form_layout

    def build_button_layout(self):
        """Maps click execution routines for decision controls."""
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 0, 25, 0)
        btn_layout.setSpacing(15)

        add_btn = QPushButton("ADD")
        add_btn.setCursor(Qt.PointingHandCursor)
        add_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #121212; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        add_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton { background-color: #e67e22; color: #ffffff; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(cancel_btn)
        return btn_layout

    def validate_and_accept(self):
        """Enforces that all entry components are selected or filled completely."""
        ack = self.ack_input.text().strip()
        sku = self.sku_dropdown.currentText()
        qty_box = self.qty_box_input.text().strip()
        qty_per = self.qty_per_input.text().strip()

        # Structural Empty Field Trap Guard
        if not ack or sku == "Choose Product SKU" or not qty_box or not qty_per:
            self.show_validation_error("All input fields must be answered before saving.")
            return

        # Double check to prevent 0 entries slipping past the validator logic boundaries
        if int(qty_box) <= 0 or int(qty_per) <= 0:
            self.show_validation_error("Quantities cannot be zero or negative values.")
            return

        self.accept()

    def show_validation_error(self, message):
        """Helper to show uniform error dialog feedback popups."""
        error_msg = QMessageBox(self)
        error_msg.setIcon(QMessageBox.Warning)
        error_msg.setWindowTitle("Invalid Entry Data")
        error_msg.setText(message)
        error_msg.setStyleSheet("""
            QMessageBox { background-color: #1a1a1a; } QLabel { color: #ffffff; font-size: 14px; }
            QPushButton { background-color: #fda528; color: #121212; padding: 5px 15px; border-radius: 4px; }
        """)
        error_msg.exec()

    def get_form_data(self):
        """
        Gathers raw contextual input text references from input slots.
        
        Returns:
            dict: Structured keys tracking string layout form parameters.
        """
        return {
            "ack": self.ack_input.text().strip(),
            "sku": self.sku_dropdown.currentText(),
            "qty_box": self.qty_box_input.text().strip(),
            "qty_per": self.qty_per_input.text().strip()
        }


class StockInPage(QWidget):
    """Main administrative presentation layout class handling item registration lists."""
    def __init__(self, current_user="admin"):
        super().__init__()
        self.current_user = current_user
        self.setup_layouts()
        self.setup_table()

    def setup_layouts(self):
        """Initializes fundamental page layouts and search action controllers."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Inner Container Frame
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
        search_input.setPlaceholderText("Search Acknowledgement, SKU, etc....")
        search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(search_input)
        control_layout.addWidget(search_container, stretch=4)

        # Explicit Trigger Button Setup
        add_stock_btn = QPushButton("+ Add New Stock")
        add_stock_btn.setCursor(Qt.PointingHandCursor)
        add_stock_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; } QPushButton:pressed { background-color: #1f1f1f; }
        """)
        add_stock_btn.clicked.connect(self.handle_add_stock_popup)
        control_layout.addWidget(add_stock_btn, stretch=1)

        self.main_layout.addLayout(control_layout)

    def setup_table(self):
        """Constructs localized spreadsheet attributes and populates standard column headers."""
        self.table = QTableView()
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Acknowledgement", "SKU", "Quantity (Box)", "Quantity per Box", "Employee ID"])
        self.table.setModel(self.table_model)
        
        # Grid layout rules definition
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
        # values = [] # Insert from API fetch handler loop to populate workspace grid on initiation
        
        self.main_layout.addWidget(self.table)

    def handle_add_stock_popup(self):
        """Instantiates custom transaction modal context on active click handlers."""
        dialog = AddStockDialog(self)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            # TODO: Backend Database Integration Hooks
            # payload = {"ack": data["ack"], "sku": data["sku"], "qty_box": int(data["qty_box"]), "qty_per": int(data["qty_per"]), "user": self.current_user}
            # requests.post("http://127.0.0.1:8000/system/inventory/stock-in", json=payload)
            
            new_row_items = [
                QStandardItem(data["ack"]),
                QStandardItem(data["sku"]),
                QStandardItem(data["qty_box"]),
                QStandardItem(data["qty_per"]),
                QStandardItem(self.current_user)
            ]
            self.table_model.appendRow(new_row_items)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = StockInPage(current_user="EmpAdminTest")
    window.show()
    sys.exit(app.exec())