import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, QRegularExpression
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QRegularExpressionValidator, QColor

class PullStockDialog(QDialog):
    """
    Dialog modal prompt window for establishing internal location staging requests (Stock Pull).
    
    Validates user constraints such as data types and empty rules before allowing save choice updates.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        """Initializes dialog geometry restrictions and transparent background attributes."""
        self.setWindowTitle("Pull Stock Request")
        self.setModal(True)
        self.setFixedSize(550, 520)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def setup_ui(self):
        """Coordinates structural component rendering boundaries."""
        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(10, 10, 10, 10)

        wrapper = QWidget()
        wrapper.setStyleSheet("""
            QWidget { background-color: #1a1a1a; border: 1px solid #2a2a2a; border-radius: 16px; }
        """)
        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 25)
        wrapper_layout.setSpacing(20)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)          # How soft/spread out the shadow is
        shadow.setXOffset(0)              # Center the shadow horizontally
        shadow.setYOffset(4)              # Push the shadow slightly downward for a natural hang
        shadow.setColor(QColor(0, 0, 0, 180)) # Dark black shadow with a smooth alpha opacity
        wrapper.setGraphicsEffect(shadow)

        # Title Branding Field Construction
        header_bar = QLabel("Pull Stock Request")
        header_bar.setAlignment(Qt.AlignCenter)
        header_bar.setStyleSheet("""
            QLabel {
                background-color: #A38A53; color: #ffffff; font-size: 18px; font-weight: bold;
                padding: 15px; border-top-left-radius: 14px; border-top-right-radius: 14px;
                border-bottom-left-radius: 0px; border-bottom-right-radius: 0px; border: none;
            }
        """)
        wrapper_layout.addWidget(header_bar)

        # Build form content and append to layout wrapper
        form_layout = self.build_form_layout()
        wrapper_layout.addLayout(form_layout)

        # Build action triggers control bars
        btn_layout = self.build_button_layout()
        wrapper_layout.addLayout(btn_layout)

        dialog_layout.addWidget(wrapper)

    def build_form_layout(self):
        """Generates item parameter dropdown pickers and stylized string entry textboxes with validators."""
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

        # Standard Alphanumeric Regex (Allows letters, digits, spaces, and hyphens)
        alphanumeric_regex = QRegularExpression(r"^[a-zA-Z0-9\s\-]*$")
        alphanumeric_validator = QRegularExpressionValidator(alphanumeric_regex, self)

        # 1. Transaction Key Registration Field (Alphanumeric constraint)
        pull_id_label = QLabel("Pull Request ID")
        pull_id_label.setStyleSheet(label_css)
        self.pull_id_input = QLineEdit()
        self.pull_id_input.setPlaceholderText("Enter Pull ID Reference")
        self.pull_id_input.setStyleSheet(input_css)
        self.pull_id_input.setValidator(alphanumeric_validator)
        form_layout.addWidget(pull_id_label)
        form_layout.addWidget(self.pull_id_input)

        # 2. Stock SKU Target Picker
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItems(["Choose Product SKU", "hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"])
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # 3. Quantity Box Field (Positive Numeric constraint)
        qty_box_label = QLabel("Quantity (Box)")
        qty_box_label.setStyleSheet(label_css)
        self.qty_box_input = QLineEdit()
        self.qty_box_input.setPlaceholderText("Enter Number of Master Boxes to Pull")
        self.qty_box_input.setStyleSheet(input_css)
        # Rejects 0 or negative ranges, strictly 1 up to 999999
        self.qty_box_input.setValidator(QIntValidator(1, 999999, self))
        form_layout.addWidget(qty_box_label)
        form_layout.addWidget(self.qty_box_input)

        # 4. Source Tracking Location Field (Alphanumeric with comma options)
        location_label = QLabel("Source Location")
        location_label.setStyleSheet(label_css)
        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("Enter Location (e.g., Aisle 4, Shelf B)")
        self.location_input.setStyleSheet(input_css)
        
        # Location Regex: Allows alphanumeric characters, spaces, hyphens, and commas
        location_regex = QRegularExpression(r"^[a-zA-Z0-9\s\,\-]*$")
        self.location_input.setValidator(QRegularExpressionValidator(location_regex, self))
        
        form_layout.addWidget(location_label)
        form_layout.addWidget(self.location_input)

        return form_layout

    def build_button_layout(self):
        """Constructs response click validation routes."""
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 0, 25, 0)
        btn_layout.setSpacing(15)

        pull_btn = QPushButton("PULL STOCK")
        pull_btn.setCursor(Qt.PointingHandCursor)
        pull_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #121212; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        pull_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton { background-color: #e67e22; color: #ffffff; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(pull_btn)
        btn_layout.addWidget(cancel_btn)
        return btn_layout

    def validate_and_accept(self):
        """Ensures that all entry components are answered completely before submitting."""
        pull_id = self.pull_id_input.text().strip()
        sku = self.sku_dropdown.currentText()
        qty_box = self.qty_box_input.text().strip()
        location = self.location_input.text().strip()

        # Input data validation traps
        if not pull_id or sku == "Choose Product SKU" or not qty_box or not location:
            self.show_validation_error("All input fields must be answered before saving.")
            return

        # Double security check to protect against zero value configurations
        if int(qty_box) <= 0:
            self.show_validation_error("Box quantity must be a positive number greater than zero.")
            return

        self.accept()

    def show_validation_error(self, message):
        """Displays formatted error tracking alert messages to the user view."""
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
        """Returns standard compiled row attributes cleanly."""
        return {
            "pull_id": self.pull_id_input.text().strip(),
            "sku": self.sku_dropdown.currentText(),
            "qty_box": self.qty_box_input.text().strip(),
            "location": self.location_input.text().strip()
        }


class StockPullPage(QWidget):
    """Presentation management view container displaying stock-pull logistics entries."""
    def __init__(self, current_user="admin"):
        super().__init__()
        self.current_user = current_user
        self.setup_layouts()
        self.setup_table()

    def setup_layouts(self):
        """Builds standard workspace control panels."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Search Bar Mapping Container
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
        search_input.setPlaceholderText("Search ID, SKU, location....")
        search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(search_input)
        control_layout.addWidget(search_container, stretch=4)

        # Staging Verification Request Trigger Action Controller Button
        action_btn = QPushButton("- Pull Stock Request")
        action_btn.setCursor(Qt.PointingHandCursor)
        action_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; } QPushButton:pressed { background-color: #1f1f1f; }
        """)
        action_btn.clicked.connect(self.handle_pull_popup)
        control_layout.addWidget(action_btn, stretch=1)

        self.main_layout.addLayout(control_layout)

    def setup_table(self):
        """Maps spreadsheet matrix tracking layouts and configures signature headers."""
        self.table = QTableView()
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Pull Request ID", "SKU", "Quantity (Box)", "Source Location", "Employee ID"])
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
        # values = [] # Run FastAPI pull queries here to automatically populate data grid lines on initiation

        self.main_layout.addWidget(self.table)

    def handle_pull_popup(self):
        """Instantiates pull dialogue and loads verified input rows into table framework."""
        dialog = PullStockDialog(self)
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            # TODO: Backend Database Integration Hooks
            # payload = {"pull_id": data["pull_id"], "sku": data["sku"], "qty_box": int(data["qty_box"]), "location": data["location"], "user": self.current_user}
            # requests.post("http://127.0.0.1:8000/system/inventory/stock-pull", json=payload)
            
            new_row_items = [
                QStandardItem(data["pull_id"]),
                QStandardItem(data["sku"]),
                QStandardItem(data["qty_box"]),
                QStandardItem(data["location"]),
                QStandardItem(self.current_user)
            ]
            self.table_model.appendRow(new_row_items)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = StockPullPage(current_user="EmpAdminTest")
    window.show()
    sys.exit(app.exec())