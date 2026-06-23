import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, 
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog, 
    QComboBox, QMessageBox, QGraphicsDropShadowEffect, QListView
)
from PySide6.QtCore import Qt, Signal, QRegularExpression, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QRegularExpressionValidator, QColor
from frontend.services.service_container import ServiceContainer
from frontend.core.session import session

import requests

from shared.schemas.rts_schema import CreateRTS, CustomerSchema, OrderSchema, RTSSchema
PLATFORMS = ["Shopee", "Shopify", "Lazada", "TikTok Shop"]


class RTSCombinedProxyModel(QSortFilterProxyModel):
    """Combines a multi-column global search filter with an exact Platform dropdown match."""
    def __init__(self):
        super().__init__()
        self._global_search_text = ""
        self._platform_filter = ""

    def set_global_search(self, text):
        self._global_search_text = text.strip().lower()
        self.invalidateFilter()

    def set_platform_filter(self, platform):
        self._platform_filter = platform.strip()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        
        # 1. Platform Filtering Check (Column 1)
        if self._platform_filter and self._platform_filter != "All Platforms":
            platform_val = (model.index(source_row, 1, source_parent).data() or "").strip()
            if platform_val != self._platform_filter:
                return False

        # 2. Global Search Check (Loops through ALL columns for a match)
        if self._global_search_text:
            match_found = False
            for col in range(model.columnCount()):
                cell_val = (model.index(source_row, col, source_parent).data() or "").lower()
                if self._global_search_text in cell_val:
                    match_found = True
                    break
            if not match_found:
                return False

        return True


class AddRecordDialog(QDialog):
    """
    Modal Dialog frame form layout for recording outbound return-to-seller requests (RTS).
    """
    def __init__(self, services : ServiceContainer, parent=None):
        super().__init__(parent)
        self.services = services
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        self.setWindowTitle("Add Record")
        self.setModal(True)
        self.setFixedSize(550, 780)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def setup_ui(self):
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

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 180))
        wrapper.setGraphicsEffect(shadow)

        header_bar = QLabel("Add RTS Record")
        header_bar.setAlignment(Qt.AlignCenter)
        header_bar.setStyleSheet("""
            QLabel {
                background-color: #A38A53; color: #ffffff; font-size: 18px; font-weight: bold;
                padding: 15px; border-top-left-radius: 14px; border-top-right-radius: 14px;
                border-bottom-left-radius: 0px; border-bottom-right-radius: 0px; border: none;
            }
        """)
        wrapper_layout.addWidget(header_bar)
        wrapper_layout.addLayout(self.build_form_fields())
        wrapper_layout.addLayout(self.build_action_controls())
        dialog_layout.addWidget(wrapper)

    def build_form_fields(self):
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

        waybill_label = QLabel("Waybill Number")
        waybill_label.setStyleSheet(label_css)
        self.waybill_input = QLineEdit()
        self.waybill_input.setPlaceholderText("Enter Alphanumeric Tracking Reference Number")
        self.waybill_input.setStyleSheet(input_css)
        
        waybill_regex = QRegularExpression(r"^[a-zA-Z0-9\s\-]*$")
        self.waybill_input.setValidator(QRegularExpressionValidator(waybill_regex, self))
        
        form_layout.addWidget(waybill_label)
        form_layout.addWidget(self.waybill_input)

        platform_label = QLabel("Platform")
        platform_label.setStyleSheet(label_css)
        self.platform_dropdown = QComboBox()
        self.platform_dropdown.addItems(["Choose E-Commerce Platform"] + PLATFORMS)
        self.platform_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(platform_label)
        form_layout.addWidget(self.platform_dropdown)

        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItem("Choose Product SKU")
        self.sku_dropdown.addItems(self.services.inventory_operation.get_inventory())

        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

        qty_label = QLabel("Quantity")
        qty_label.setStyleSheet(label_css)
        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Enter Returned Product Item Quantity (Numbers Only)")
        self.qty_input.setStyleSheet(input_css)
        self.qty_input.setValidator(QIntValidator(1, 999999, self))
        form_layout.addWidget(qty_label)
        form_layout.addWidget(self.qty_input)

        customer_name_label = QLabel("Customer Name")
        customer_name_label.setStyleSheet(label_css)
        self.customer_name_input = QLineEdit()
        self.customer_name_input.setPlaceholderText("Enter Customer Full Name")
        self.customer_name_input.setStyleSheet(input_css)
        form_layout.addWidget(customer_name_label)
        form_layout.addWidget(self.customer_name_input)

        customer_contact_label = QLabel("Customer Contact")
        customer_contact_label.setStyleSheet(label_css)
        self.customer_contact_input = QLineEdit()
        self.customer_contact_input.setPlaceholderText("Enter Customer Contact Number")
        self.customer_contact_input.setStyleSheet(input_css)
        form_layout.addWidget(customer_contact_label)
        form_layout.addWidget(self.customer_contact_input)

        reason_label = QLabel("Reason")
        reason_label.setStyleSheet(label_css)
        self.reason_input = QLineEdit()
        self.reason_input.setPlaceholderText("Enter Reason for Return (Optional)")
        self.reason_input.setStyleSheet(input_css)
        form_layout.addWidget(reason_label)
        form_layout.addWidget(self.reason_input)

        return form_layout

    def build_action_controls(self):
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 0, 25, 0)
        btn_layout.setSpacing(15)

        add_btn = QPushButton("ADD RECORD")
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
        waybill  = self.waybill_input.text().strip()
        platform = self.platform_dropdown.currentText()
        sku      = self.sku_dropdown.currentText()
        qty      = self.qty_input.text().strip()

        if not waybill or platform == "Choose E-Commerce Platform" or sku == "Choose Product SKU" or not qty:
            self.show_validation_error("All input fields must be answered before saving.")
            return

        if int(qty) <= 0:
            self.show_validation_error("Quantity must be a positive configuration number higher than zero.")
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
        return {
            "waybill":          self.waybill_input.text().strip(),
            "platform":         self.platform_dropdown.currentText(),
            "sku":              self.sku_dropdown.currentText(),
            "qty":              self.qty_input.text().strip(),
            "customer_name":    self.customer_name_input.text().strip() or "N/A",
            "customer_contact": self.customer_contact_input.text().strip() or "N/A",
            "reason":           self.reason_input.text().strip()
        }


class RTSRecordPage(QWidget):
    """Main dashboard presentation grid page layout tracking verified RTS return records."""
    record_added = Signal(str)

    def __init__(self, services : ServiceContainer):
        super().__init__()
        self.services = services
        self.setup_data_table()
        self.setup_base_layouts()
        self.load_data()

    def setup_base_layouts(self):
        """Initializes application layout windows and configures dual-filtering query options."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # Global multi-column search box wrapper container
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

        self.global_search = QLineEdit()
        self.global_search.setPlaceholderText("Search Waybill, SKU, Quantity, Employee ID...")
        self.global_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.global_search.textChanged.connect(self._on_search_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.global_search)
        control_layout.addWidget(search_container, stretch=3)

        # Platform filter drop-down component configuration (BROUGHT BACK!)
        self.platform_filter = QComboBox()
        self.platform_filter.setView(QListView())
        self.platform_filter.addItem("All Platforms")
        self.platform_filter.addItems(PLATFORMS)
        self.platform_filter.setStyleSheet("""
            QComboBox {
                background-color: #1e1e1e;
                color: #E3E3E3;
                border: 1px solid #2a2a2a;
                border-left: 3px solid #FFD8A1;
                border-radius: 5px;
                padding: 10px 12px;
                font-size: 14px;
            }
            QComboBox:hover { border-color: #fda528; }
            QComboBox::drop-down { border: none; }
            QComboBox::down-arrow {
                image: url(frontend/assets/dropdown.svg);
                width: 12px; height: 12px; padding-right: 10px;
            }
            QComboBox QAbstractItemView {
                background-color: #1e1e1e;
                color: #E3E3E3;
                border: 1px solid #2a2a2a;
                selection-background-color: #A38A53;
                selection-color: #ffffff;
                outline: 0;
            }
        """)
        self.platform_filter.currentIndexChanged.connect(self._on_platform_changed)
        control_layout.addWidget(self.platform_filter, stretch=1)

        # Add Record trigger operational button
        action_btn = QPushButton("+ Add Record")
        action_btn.setCursor(Qt.PointingHandCursor)
        action_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; }
            QPushButton:pressed { background-color: #1f1f1f; }
        """)
        action_btn.clicked.connect(self.handle_add_record_popup)
        control_layout.addWidget(action_btn, stretch=1)

        self.main_layout.addLayout(control_layout)
        self.main_layout.addWidget(self.table)

    def setup_data_table(self):
        """Constructs localized model spreadsheet matrix views linked behind combined filter proxy."""
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Waybill Number", "Platform", "SKU", "Quantity", "Customer Name", "Customer Contact", "Reason", "Employee ID"])

        # Use our custom class that coordinates search string + dropdown platform choice together
        self.proxy_model = RTSCombinedProxyModel()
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
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.table.horizontalHeader().setMinimumSectionSize(140)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.table.setHorizontalScrollMode(QAbstractItemView.ScrollPerPixel)

    def _on_search_changed(self, text):
        """Triggers the proxy's multi-column evaluator."""
        self.proxy_model.set_global_search(text)

    def _on_platform_changed(self, index):
        """Triggers the proxy's platform string match filter."""
        selected = self.platform_filter.currentText()
        self.proxy_model.set_platform_filter(selected)

    def handle_add_record_popup(self):
        """Launches popout overlay and appends validated rows into database grids."""
        dialog = AddRecordDialog(self.services, self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(
                main_geo.center().x() - (dialog.width() // 2),
                main_geo.center().y() - (dialog.height() // 2)
            )
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            payload = CreateRTS(
                customer=CustomerSchema(
                    name = data["customer_name"],
                    contact = data["customer_contact"],
                ),
                order=OrderSchema(
                    waybill =   data["waybill"],
                    courier =          "NaN",
                    platform =         data["platform"],
                    sku =              data["sku"],
                    quantity =         int(data["qty"])),
                rts= RTSSchema(
                    reason=data["reason"]
                )
            )

            result = self.services.rts_management.add_record(payload.model_dump())

            if result:
                self.load_data()

    def load_data(self):
        self.table_model.removeRows(0, self.table_model.rowCount())

        records = self.services.rts_management.get_rts_records()

        if not records:
            return

        for item in records:
            self.table_model.appendRow([
                QStandardItem(str(item.get("waybill", ""))),
                QStandardItem(str(item.get("platform", ""))),
                QStandardItem(str(item.get("product_id", ""))),
                QStandardItem(str(item.get("quantity", ""))),
                QStandardItem(str(item.get("customer_name", ""))),
                QStandardItem(str(item.get("customer_contact", ""))),
                QStandardItem(str(item.get("reason", ""))),
                QStandardItem(str(item.get("employee_id", "")))
            ])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")

    services = ServiceContainer(session)
    window = RTSRecordPage(services=services)
    window.show()
    sys.exit(app.exec())