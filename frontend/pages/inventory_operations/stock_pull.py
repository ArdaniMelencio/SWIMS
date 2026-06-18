import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QGraphicsDropShadowEffect, QListView
)
from PySide6.QtCore import Qt, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QColor

PRODUCT_NAMES = [
    "Advanced Hair Density Spray",
    "Anti-Aging Tallow Cleanser",
    "Anti-Aging Tallow Cream",
    "Anti-Aging Tallow Day Cream"
]

SKU_CHOICES = ["hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"]


class StockPullProxyModel(QSortFilterProxyModel):
    """
    Custom filter engine routing rule for inbound tracking staging operations.
    
    Filters data rows by an exact Product Name selection dropdown while simultaneously 
    searching via text matching against Product Name, SKU, Box Quantity, Location, OR Employee ID.
    """
    def __init__(self):
        super().__init__()
        self._search_query = ""
        self._product_filter = ""

    def set_search_query(self, text):
        self._search_query = text.strip().lower()
        self.invalidateFilter()

    def set_product_filter(self, name):
        self._product_filter = name.strip()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        
        # Grab cell values across all target columns
        name_val = (model.index(source_row, 0, source_parent).data() or "").strip()
        sku_val  = (model.index(source_row, 1, source_parent).data() or "").lower()
        qty_val  = (model.index(source_row, 2, source_parent).data() or "").strip()
        loc_val  = (model.index(source_row, 3, source_parent).data() or "").lower()
        emp_val  = (model.index(source_row, 4, source_parent).data() or "").lower()

        # Product name drop-down exact filter matching check
        name_ok = (name_val == self._product_filter) if self._product_filter else True
        
        # Comprehensive text query parsing engine across row text
        search_ok = True
        if self._search_query:
            search_ok = (
                (self._search_query in name_val.lower()) or
                (self._search_query in sku_val) or
                (self._search_query in qty_val) or
                (self._search_query in loc_val) or
                (self._search_query in emp_val)
            )

        return name_ok and search_ok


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
        self.setFixedSize(550, 440) # Shrunk window height cleanly since ID is removed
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
        
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 180))
        wrapper.setGraphicsEffect(shadow)

        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 25)
        wrapper_layout.setSpacing(20)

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
        wrapper_layout.addLayout(self.build_form_layout())
        wrapper_layout.addLayout(self.build_button_layout())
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

        # 1. Stock SKU Target Dropdown Selector Picker
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItem("Choose Product SKU")
        self.sku_dropdown.addItems(SKU_CHOICES)
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # 2. Quantity Box Field (Positive Numeric constraint)
        qty_box_label = QLabel("Quantity (Box)")
        qty_box_label.setStyleSheet(label_css)
        self.qty_box_input = QLineEdit()
        self.qty_box_input.setPlaceholderText("Enter Number of Master Boxes to Pull (Numbers Only)")
        self.qty_box_input.setStyleSheet(input_css)
        self.qty_box_input.setValidator(QIntValidator(1, 999999, self))
        form_layout.addWidget(qty_box_label)
        form_layout.addWidget(self.qty_box_input)

        # 3. Source Tracking Location Field
        location_label = QLabel("Source Location")
        location_label.setStyleSheet(label_css)
        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("Enter Location (e.g., Aisle 4, Shelf B)")
        self.location_input.setStyleSheet(input_css)
        form_layout.addWidget(location_label)
        form_layout.addWidget(self.location_input)

        return form_layout

    def build_button_layout(self):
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
        sku = self.sku_dropdown.currentText()
        qty_box = self.qty_box_input.text().strip()
        location = self.location_input.text().strip()

        if sku == "Choose Product SKU" or not qty_box or not location:
            self.show_validation_error("All input fields must be answered before saving.")
            return

        if int(qty_box) <= 0:
            self.show_validation_error("Box quantity must be a positive number greater than zero.")
            return

        self.accept()

    def show_validation_error(self, message):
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
        sku_key = self.sku_dropdown.currentText()
        
        # Automatic Name Mapper dependent on chosen product SKU
        product_mappings = {
            "tallowcream": "Anti-Aging Tallow Cream",
            "tallowdaycream": "Anti-Aging Tallow Day Cream",
            "tallowcleanser": "Anti-Aging Tallow Cleanser",
            "hairdensityspray": "Advanced Hair Density Spray"
        }
        product_name = product_mappings.get(sku_key, "Unknown Product Name")

        return {
            "product_name": product_name,
            "sku": sku_key,
            "qty_box": self.qty_box_input.text().strip(),
            "location": self.location_input.text().strip()
        }


class StockPullPage(QWidget):
    """Presentation management view container displaying stock-pull logistics entries."""
    def __init__(self, services=None, current_user="admin"):
        super().__init__()
        self.central_user_session = current_user
        self.setup_layouts()
        self.setup_table()

    def setup_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Mixed Query Search Container Box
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
        self.mixed_text_search.setPlaceholderText("Search Name, SKU, Box, Location, or Employee...")
        self.mixed_text_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.mixed_text_search.textChanged.connect(self._on_search_query_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.mixed_text_search)
        control_layout.addWidget(search_container, stretch=3)

        # Official Product Name Target Filter Selector Dropdown
        self.product_filter = QComboBox()
        self.product_filter.setView(QListView())
        self.product_filter.addItem("All Products")
        self.product_filter.addItems(PRODUCT_NAMES)
        self.product_filter.setStyleSheet("""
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
        self.product_filter.currentIndexChanged.connect(self._on_product_filter_changed)
        control_layout.addWidget(self.product_filter, stretch=1)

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
        self.table_model.setHorizontalHeaderLabels(["Product Name", "SKU", "Quantity (Box)", "Source Location", "Employee ID"])
        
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

    def _on_search_query_changed(self, text):
        self.proxy_model.set_search_query(text)

    def _on_product_filter_changed(self, index):
        selected = self.product_filter.currentText()
        self.proxy_model.set_product_filter("" if selected == "All Products" else selected)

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
            # payload = {"product_name": data["product_name"], "sku": data["sku"], "qty_box": int(data["qty_box"]), "location": data["location"], "user": self.central_user_session}
            # requests.post("http://127.0.0.1:8000/system/inventory/stock-pull", json=payload)
            
            new_row_items = [
                QStandardItem(data["product_name"]),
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