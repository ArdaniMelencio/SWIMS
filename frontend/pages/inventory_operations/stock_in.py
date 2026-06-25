import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QGraphicsDropShadowEffect, QListView
)
from PySide6.QtCore import Qt, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QColor
from frontend.services.service_container import ServiceContainer
from frontend.core.session import session

class StockInProxyModel(QSortFilterProxyModel):
    """
    Custom filter engine routing rule.
    
    Allows filtering rows by an exact SKU selection dropdown while simultaneously 
    searching via text matching against SKU, Quantity (Box), Quantity per Box, 
    OR Employee ID.
    """
    def __init__(self):
        super().__init__()
        self._search_query = ""
        self._sku_filter = ""

    def set_search_query(self, text):
        self._search_query = text.strip().upper()
        self.invalidateFilter()

    def set_sku_filter(self, sku):
        self._sku_filter = sku.strip()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        
        # Grab cell values across all remaining target columns
        name_val = (model.index(source_row, 0, source_parent).data() or "").strip()
        sku_val  = (model.index(source_row, 1, source_parent).data() or "").upper()
        qty_val  = (model.index(source_row, 2, source_parent).data() or "").strip()
        emp_val  = (model.index(source_row, 3, source_parent).data() or "").upper()

        # SKU drop-down criteria check
        sku_ok = (sku_val == self._sku_filter) if self._sku_filter != "" else True
        
        # Multi-field search mapping matching text query against metadata parameters
        search_ok = True
        if self._search_query:
            search_ok = (
                self._search_query in name_val.upper() or
                self._search_query in sku_val or
                self._search_query in qty_val or
                self._search_query in emp_val
            )

        return sku_ok and search_ok


class AddStockDialog(QDialog):
    """Modal Dialog form for recording new inventory allocations (Stock In)."""
    def __init__(self, services : ServiceContainer, parent=None):
        super().__init__(parent)

        self.services = services

        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        self.setWindowTitle("Add Stocks")
        self.setModal(True)
        # Reduced vertical size from 520 to 440 since Acknowledgement field is removed
        self.setFixedSize(550, 440)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint) # pyright: ignore[reportAttributeAccessIssue]
        self.setAttribute(Qt.WA_TranslucentBackground) # pyright: ignore[reportAttributeAccessIssue]

    def setup_ui(self):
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

        header_bar = QLabel("Add Stocks")
        header_bar.setAlignment(Qt.AlignCenter) # pyright: ignore[reportAttributeAccessIssue]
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

        # SKU Dropdown
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItem("Choose Product SKU")

        for item in self.services.inventory_operation.get_inventory():
            self.sku_dropdown.addItem(item)

        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        positive_int_validator = QIntValidator(1, 999999, self)

        # Quantity Box Input
        qty_box_label = QLabel("Quantity (Box)")
        qty_box_label.setStyleSheet(label_css)
        self.qty_box_input = QLineEdit()
        self.qty_box_input.setPlaceholderText("Enter Box Quantity")
        self.qty_box_input.setStyleSheet(input_css)
        self.qty_box_input.setValidator(positive_int_validator)
        form_layout.addWidget(qty_box_label)
        form_layout.addWidget(self.qty_box_input)

        # Unit Item Count Per Box Input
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
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 0, 25, 0)
        btn_layout.setSpacing(15)

        add_btn = QPushButton("ADD")
        add_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        add_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #121212; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        add_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        cancel_btn.setStyleSheet("""
            QPushButton { background-color: #e67e22; color: #ffffff; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(cancel_btn)
        return btn_layout

    def validate_and_accept(self):
        sku = self.sku_dropdown.currentText()
        qty_box = self.qty_box_input.text().strip()
        qty_per = self.qty_per_input.text().strip()

        if sku == "Choose Product SKU" or not qty_box or not qty_per:
            self.show_validation_error("All input fields must be answered before saving.")
            return

        if int(qty_box) <= 0 or int(qty_per) <= 0:
            self.show_validation_error("Quantities cannot be zero or negative values.")
            return

        self.accept()

    def show_validation_error(self, message):
        error_msg = QMessageBox(self)
        error_msg.setIcon(QMessageBox.Warning) # pyright: ignore[reportAttributeAccessIssue]
        error_msg.setWindowTitle("Invalid Entry Data")
        error_msg.setText(message)
        error_msg.setStyleSheet("""
            QMessageBox { background-color: #1a1a1a; } QLabel { color: #ffffff; font-size: 14px; }
            QPushButton { background-color: #fda528; color: #121212; padding: 5px 15px; border-radius: 4px; }
        """)
        error_msg.exec()

    def get_form_data(self):
        return {
            "inventory_id": self.sku_dropdown.currentText(),
            "qty_box": self.qty_box_input.text().strip(),
            "qty_per_box": self.qty_per_input.text().strip()
        }


class StockInPage(QWidget):
    """Main administrative presentation layout class handling item registration lists."""
    def __init__(self, services):
        super().__init__()

        self.services = services

        self.setup_layouts()
        self.setup_table()
        self.load_data()

    def setup_layouts(self):
        """Initializes fundamental page layouts and multi-field filtering query search components."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Mixed Text Search Box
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
            search_icon.setPixmap(pixmap.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation)) # pyright: ignore[reportAttributeAccessIssue]
        search_icon.setStyleSheet("border: none; background: transparent;")

        self.mixed_text_search = QLineEdit()
        self.mixed_text_search.setPlaceholderText("Search SKU, Box, Qty, or Employee ID...")
        self.mixed_text_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.mixed_text_search.textChanged.connect(self._on_search_query_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.mixed_text_search)
        control_layout.addWidget(search_container, stretch=3)

        # Product SKU Target Filter Selector Dropdown
        self.sku_filter = QComboBox()
        self.sku_filter.setView(QListView())
        self.sku_filter.addItem("All SKUs")
        '''inventories = self.services.inventory_operation.get_inventory()

        for item in inventories:
            self.sku_filter.addItem(item["sku"])'''
        inventories = self.services.inventory_operation.get_inventory()

        
        for item in inventories:
            self.sku_filter.addItem(item)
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

        # Add Stock Record Activation Control Button Trigger
        add_stock_btn = QPushButton("+ Add New Stock")
        add_stock_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        add_stock_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; } QPushButton:pressed { background-color: #1f1f1f; }
        """)
        add_stock_btn.clicked.connect(self.handle_add_stock_popup)
        control_layout.addWidget(add_stock_btn, stretch=1)

        self.main_layout.addLayout(control_layout)

    def setup_table(self):
        """Constructs localized table attributes mapped down into our proxy routing layer rules."""
        self.table_model = QStandardItemModel()
        # Removed "Acknowledgement" column header
        self.table_model.setHorizontalHeaderLabels(["Product Name", "SKU", "Quantity (per Product)", "Employee ID", "Date & Time"])
        
        self.proxy_model = StockInProxyModel()
        self.proxy_model.setSourceModel(self.table_model)

        self.table = QTableView()
        self.table.setModel(self.proxy_model)
        
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers) # pyright: ignore[reportAttributeAccessIssue]
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows) # pyright: ignore[reportAttributeAccessIssue]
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
        header.setSectionResizeMode(QHeaderView.Stretch) # pyright: ignore[reportAttributeAccessIssue]
        self.main_layout.addWidget(self.table)

    def _on_search_query_changed(self, text):
        """Pushes textual keystroke content down to proxy parameters query pipelines."""
        self.proxy_model.set_search_query(text)

    def _on_sku_filter_changed(self, index):
        """Pushes drop-down requirements to filter engine bounds rules configurations."""
        selected = self.sku_filter.currentText()
        self.proxy_model.set_sku_filter("" if selected == "All SKUs" else selected)

    def handle_add_stock_popup(self):
        """Instantiates custom transaction modal content on active click handlers."""
        dialog = AddStockDialog(self.services, self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(
                main_geo.center().x() - (dialog.width() // 2),
                main_geo.center().y() - (dialog.height() // 2)
            )

        if dialog.exec() == QDialog.Accepted: # pyright: ignore[reportAttributeAccessIssue]
            data = dialog.get_form_data()

            payload = {
                "inventory_id": data["inventory_id"],
                "quantity_received": (
                    int(data["qty_box"]) * int(data["qty_per_box"])
                )
            }
            
            result = self.services.inventory_operation.stock_in(payload)

            if "detail" in result:
                QMessageBox.warning(
                    self,
                    "Error",
                    str(result["detail"])
                )
                return
            
            self.load_data()
    
    def load_data(self):
        self.table_model.removeRows(0, self.table_model.rowCount())

        records = self.services.inventory_operation.get_stock_in()

        if not records:
            return

        for item in records:
            self.table_model.appendRow([
                QStandardItem(str(item.get("product_name", ""))),
                QStandardItem(str(item.get("inventory_id", ""))),
                QStandardItem(str(item.get("quantity", ""))),
                QStandardItem(str(item.get("employee_id", ""))),
                QStandardItem(str(item.get("created_at", "")))
            ])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    services = ServiceContainer()
    window = StockInPage(services)
    window.show()
    sys.exit(app.exec())