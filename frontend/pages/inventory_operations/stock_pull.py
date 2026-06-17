import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QGraphicsDropShadowEffect, QListView
)
from PySide6.QtCore import Qt, QRegularExpression, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QRegularExpressionValidator, QColor

# Dummy records to populate table on startup
DUMMY_STOCK_PULL_RECORDS = [
    ("REQ-001", "tallowcream", "5", "Aisle 4, Shelf B", "EMP001"),
    ("REQ-002", "hairdensityspray", "12", "Aisle 2, Shelf A", "EMP002"),
    ("REQ-003", "tallowdaycream", "8", "Aisle 4, Shelf C", "EMP001"),
    ("REQ-004", "tallowcleanser", "20", "Aisle 1, Shelf D", "EMP003"),
]

SKU_CHOICES = ["hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"]


class StockPullProxyModel(QSortFilterProxyModel):
    """
    Custom filter engine routing rule for inbound tracking staging operations.
    
    Filters data rows by an exact SKU selection dropdown while simultaneously 
    searching via text matching against Pull Request IDs OR Source Tracking Locations.
    """
    def __init__(self):
        super().__init__()
        self._search_query = ""
        self._sku_filter = ""

    def set_search_query(self, text):
        self._search_query = text.strip().lower()
        self.invalidateFilter()

    def set_sku_filter(self, sku):
        self._sku_filter = sku.strip()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        
        # Grab explicit cell values across target horizontal index layouts
        id_val  = (model.index(source_row, 0, source_parent).data() or "").lower()
        sku_val = (model.index(source_row, 1, source_parent).data() or "").strip()
        loc_val = (model.index(source_row, 3, source_parent).data() or "").lower()

        # SKU drop-down criteria check
        sku_ok = (sku_val == self._sku_filter) if self._sku_filter else True
        
        # Text query criteria check: matches Pull Request ID OR Source Location columns
        search_ok = True
        if self._search_query:
            search_ok = (self._search_query in id_val) or (self._search_query in loc_val)

        return sku_ok and search_ok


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
        """Coordinates structural component rendering boundaries with clean drop shadow effects."""
        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(10, 10, 10, 10)

        wrapper = QWidget()
        wrapper.setStyleSheet("""
            QWidget { background-color: #1a1a1a; border: 1px solid #2a2a2a; border-radius: 16px; }
        """)
        
        # Soft ambient depth canvas drop shadow initialization
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 180))
        wrapper.setGraphicsEffect(shadow)

        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 25)
        wrapper_layout.setSpacing(20)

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
        self.pull_id_input.setPlaceholderText("Enter Alphanumeric Pull ID Reference")
        self.pull_id_input.setStyleSheet(input_css)
        self.pull_id_input.setValidator(alphanumeric_validator)
        form_layout.addWidget(pull_id_label)
        form_layout.addWidget(self.pull_id_input)

        # 2. Stock SKU Target Picker
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItem("Choose Product SKU")
        self.sku_dropdown.addItems(SKU_CHOICES)
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # 3. Quantity Box Field (Positive Numeric constraint)
        qty_box_label = QLabel("Quantity (Box)")
        qty_box_label.setStyleSheet(label_css)
        self.qty_box_input = QLineEdit()
        self.qty_box_input.setPlaceholderText("Enter Number of Master Boxes to Pull (Numbers Only)")
        self.qty_box_input.setStyleSheet(input_css)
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

        if not pull_id or sku == "Choose Product SKU" or not qty_box or not location:
            self.show_validation_error("All input fields must be answered before saving.")
            return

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
    def __init__(self, services, current_user="admin"):
        super().__init__()
        self.central_user_session = current_user
        self.setup_layouts()
        self.setup_table()
        self.load_initial_data()

    def setup_layouts(self):
        """Builds standard workspace control panels with dual multi-field filter configurations."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Mixed Query Search Container Box (Queries Pull Request ID OR Source Location)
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

        self.mixed_text_search = QLineEdit()
        self.mixed_text_search.setPlaceholderText("Search Pull ID or Source Location...")
        self.mixed_text_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.mixed_text_search.textChanged.connect(self._on_search_query_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.mixed_text_search)
        control_layout.addWidget(search_container, stretch=3)

        # SKU Category Filter Dropdown
        self.sku_filter = QComboBox()
        self.sku_filter.setView(QListView())
        self.sku_filter.addItem("All SKUs")
        self.sku_filter.addItems(SKU_CHOICES)
        self.sku_filter.setStyleSheet("""
            QComboBox {
                background-color: #1e1e1e; color: #E3E3E3; border: 1px solid #2a2a2a;
                border-left: 3px solid #FFD8A1; border-radius: 5px; padding: 10px 12px; font-size: 14px;
            }
            QComboBox:hover { border-color: #fda528; }
            QComboBox::drop-down { border: none; }
            QComboBox::down-arrow {
                image: url(frontend/assets/dropdown.svg); width: 12px; height: 12px; padding-right: 10px;
            }
            QComboBox QAbstractItemView {
                background-color: #1e1e1e; color: #E3E3E3; border: 1px solid #2a2a2a;
                selection-background-color: #A38A53; selection-color: #ffffff; outline: 0;
            }
        """)
        self.sku_filter.currentIndexChanged.connect(self._on_sku_filter_changed)
        control_layout.addWidget(self.sku_filter, stretch=1)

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
        """Maps spreadsheet matrix tracking layouts cleanly backed by our proxy filter model layers."""
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Pull Request ID", "SKU", "Quantity (Box)", "Source Location", "Employee ID"])
        
        self.proxy_model = StockPullProxyModel()
        self.proxy_model.setSourceModel(self.table_model)

        self.table = QTableView()
        self.table.setModel(self.proxy_model)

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
        self.main_layout.addWidget(self.table)

    #remove if wala na mock
    def load_initial_data(self):
        """Loads dataset rows into baseline model matrix containers on startup initialization."""
        for req_id, sku, qty, location, emp in DUMMY_STOCK_PULL_RECORDS:
            self.table_model.appendRow([
                QStandardItem(req_id),
                QStandardItem(sku),
                QStandardItem(qty),
                QStandardItem(location),
                QStandardItem(emp)
            ])

    def _on_search_query_changed(self, text):
        """Pushes real-time search field content mutations down to the proxy model query rules."""
        self.proxy_model.set_search_query(text)

    def _on_sku_filter_changed(self, index):
        """Routes chosen SKU parameters directly to proxy filter execution slots."""
        selected = self.sku_filter.currentText()
        self.proxy_model.set_sku_filter("" if selected == "All SKUs" else selected)

    def handle_pull_popup(self):
        """Instantiates pull dialogue and loads verified input rows into table framework."""
        dialog = PullStockDialog(self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(
                main_geo.center().x() - (dialog.width() // 2),
                main_geo.center().y() - (dialog.height() // 2)
            )

        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            # TODO: Backend Database Integration Hooks
            # payload = {"pull_id": data["pull_id"], "sku": data["sku"], "qty_box": int(data["qty_box"]), "location": data["location"], "user": self.central_user_session}
            # requests.post("http://127.0.0.1:8000/system/inventory/stock-pull", json=payload)
            
            new_row_items = [
                QStandardItem(data["pull_id"]),
                QStandardItem(data["sku"]),
                QStandardItem(data["qty_box"]),
                QStandardItem(data["location"]),
                QStandardItem(str(self.central_user_session))
            ]
            self.table_model.appendRow(new_row_items)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = StockPullPage(current_user="EmpAdminTest")
    window.show()
    sys.exit(app.exec())