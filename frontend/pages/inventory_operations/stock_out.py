import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QGraphicsDropShadowEffect, QListView
)
from PySide6.QtCore import Qt, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QColor

# Dummy records to populate table on startup
DUMMY_STOCK_OUT_RECORDS = [
    ("Anti-Aging Tallow Cream", "tallowcream", "15", "EMP001"),
    ("Advanced Hair Density Spray", "hairdensityspray", "30", "EMP002"),
    ("Anti-Aging Tallow Day Cream", "tallowdaycream", "12", "EMP001"),
    ("Anti-Aging Tallow Cleanser", "tallowcleanser", "25", "EMP003"),
]

PRODUCT_NAMES = [
    "Advanced Hair Density Spray",
    "Anti-Aging Tallow Cleanser",
    "Anti-Aging Tallow Cream",
    "Anti-Aging Tallow Day Cream"
]


class StockOutProxyModel(QSortFilterProxyModel):
    """
    Custom filter engine routing rule for outbound transactions.
    
    Filters data rows by an exact Product Name selection dropdown while simultaneously 
    searching via text matching against SKU substrings OR Employee IDs.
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
        
        # Grab explicit cell values across target horizontal indices
        name_val = (model.index(source_row, 0, source_parent).data() or "").strip()
        sku_val  = (model.index(source_row, 1, source_parent).data() or "").lower()
        emp_val  = (model.index(source_row, 3, source_parent).data() or "").lower()

        # Product name drop-down exact filter matching check
        name_ok = (name_val == self._product_filter) if self._product_filter else True
        
        # Search text block verification: checks against SKU OR Employee ID columns
        search_ok = True
        if self._search_query:
            search_ok = (self._search_query in sku_val) or (self._search_query in emp_val)

        return name_ok and search_ok


class DispatchStockDialog(QDialog):
    """
    Form dialog context window for processing asset tracking distribution assignments (Stock Out).
    
    Automatically handles product name formatting mapping based on selected item SKUs.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        """Maps fixed boundaries and sets transparency tracking canvas properties."""
        self.setWindowTitle("Dispatch Stock")
        self.setModal(True)
        self.setFixedSize(550, 360)  
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def setup_ui(self):
        """Assembles internal containment frames, structures spacing, and applies drop shadow effects."""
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

        # Ambient Glow Canvas Elevation Shadow
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 180))
        wrapper.setGraphicsEffect(shadow)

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
        """Encapsulates input field properties and applies formatting constraints to numeric values."""
        form_layout = QVBoxLayout()
        form_layout.setContentsMargins(25, 5, 25, 5)
        form_layout.setSpacing(15)

        input_css = """
            QComboBox, QLineEdit {
                background-color: #242424; border: 1px solid #3a3a3a; border-radius: 6px;
                color: #ffffff; padding: 8px 12px; font-size: 14px;
            }
            QComboBox:focus, QLineEdit:focus { border: 1px solid #fda528; }
            QComboBox::drop-down { border: none; padding-right: 10px; }
            QAbstractItemView { background-color: #242424; color: #ffffff; border: 1px solid #3a3a3a; selection-background-color: #A38A53; }
        """
        label_css = "QLabel { color: #E3E3E3; font-size: 14px; font-weight: bold; border: none; }"

        # 1. SKU Element Dropdown Selector
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItems(["Choose Product SKU", "hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"])
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        # 2. Quantity Dispatched Element (Positive Numeric Constraint)
        qty_label = QLabel("Quantity (per Product)")
        qty_label.setStyleSheet(label_css)
        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Enter Quantity per Item Dispatched")
        self.qty_input.setStyleSheet(input_css)
        self.qty_input.setValidator(QIntValidator(1, 999999, self))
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
        """Mandates all fields are answered with valid data values before submitting."""
        sku = self.sku_dropdown.currentText()
        qty = self.qty_input.text().strip()

        if sku == "Choose Product SKU" or not qty:
            self.show_validation_error("All input fields must be answered before saving.")
            return

        if int(qty) <= 0:
            self.show_validation_error("Quantity must be a positive number greater than zero.")
            return

        self.accept()

    def show_validation_error(self, message):
        """Displays formatted error validation box responses."""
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
        """Exposes raw items and automatically maps the text values into official descriptions."""
        sku_key = self.sku_dropdown.currentText()
        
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
            "qty": self.qty_input.text().strip()
        }


class StockOutPage(QWidget):
    """Container workspace layout for tracking outbound fulfillment distribution rows."""
    def __init__(self, services, current_user="admin"):
        super().__init__()
        self.central_user_session = current_user
        self.setup_layouts()
        self.setup_table()
        self.load_initial_data()

    def setup_layouts(self):
        """Builds standardized bounding paddings and initializes interactive multi-field filters."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Mixed Text Search Box (Queries SKU strings OR Employee ID cells dynamically)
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
        self.mixed_text_search.setPlaceholderText("Search by SKU or Employee ID...")
        self.mixed_text_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.mixed_text_search.textChanged.connect(self._on_search_query_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.mixed_text_search)
        control_layout.addWidget(search_container, stretch=3)

        # Official Product Name Target Filter Dropdown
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

        # Outbound Dispatch Action Controller Setup
        action_btn = QPushButton("- Dispatch Stock")
        action_btn.setCursor(Qt.PointingHandCursor)
        action_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; } QPushButton:pressed { background-color: #1f1f1f; }
        """)
        action_btn.clicked.connect(self.handle_dispatch_popup)
        control_layout.addWidget(action_btn, stretch=1)

        self.main_layout.addLayout(control_layout)

    def setup_table(self):
        """Assembles spreadsheet matrix views managed cleanly behind the custom proxy model layers."""
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Product Name", "SKU", "Quantity (per Product)", "Employee ID"])
        
        self.proxy_model = StockOutProxyModel()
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

    #mock mock
    def load_initial_data(self):
        """Pre-populates the source dataset model rows on startup instantiation."""
        for name, sku, qty, emp in DUMMY_STOCK_OUT_RECORDS:
            self.table_model.appendRow([
                QStandardItem(name),
                QStandardItem(sku),
                QStandardItem(qty),
                QStandardItem(emp)
            ])

    def _on_search_query_changed(self, text):
        """Pushes current search textbox keystrokes to the filtering query execution pipeline."""
        self.proxy_model.set_search_query(text)

    def _on_product_filter_changed(self, index):
        """Routes selected drop-down category titles to the proxy constraint rule parameters."""
        selected = self.product_filter.currentText()
        self.proxy_model.set_product_filter("" if selected == "All Products" else selected)

    def handle_dispatch_popup(self):
        """Launches contextual popup frames and updates spreadsheet values on confirmation."""
        dialog = DispatchStockDialog(self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(
                main_geo.center().x() - (dialog.width() // 2),
                main_geo.center().y() - (dialog.height() // 2)
            )

        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            # TODO: Backend Database Integration Hooks
            # payload = {"product_name": data["product_name"], "sku": data["sku"], "qty": int(data["qty"]), "dispatcher": self.central_user_session}
            # requests.post("http://127.0.0.1:8000/system/inventory/stock-out", json=payload)
            
            new_row_items = [
                QStandardItem(data["product_name"]),
                QStandardItem(data["sku"]),
                QStandardItem(data["qty"]),
                QStandardItem(str(self.central_user_session))
            ]
            self.table_model.appendRow(new_row_items)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = StockOutPage(current_user="EmpAdminTest")
    window.show()
    sys.exit(app.exec())