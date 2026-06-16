import sys
from PySide6.QtWidgets import (
<<<<<<< HEAD
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, 
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog, 
    QComboBox, QMessageBox, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, Signal, QRegularExpression
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QIntValidator, QRegularExpressionValidator, QColor
=======
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog,
    QComboBox, QMessageBox, QListView
)
from PySide6.QtCore import Qt, Signal, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6


# Dummy records only
DUMMY_RECORDS = [
    ("WB-20240601-001", "Shopee",      "tallowcream",       "2", "EMP001"),
    ("WB-20240601-002", "Lazada",      "hairdensityspray",  "1", "EMP002"),
    ("WB-20240602-003", "TikTok Shop", "tallowdaycream",    "3", "EMP001"),
    ("WB-20240602-004", "Shopify",     "tallowcleanser",    "1", "EMP003"),
    ("WB-20240603-005", "Shopee",      "hairdensityspray",  "2", "EMP002"),
    ("WB-20240603-006", "Lazada",      "tallowcream",       "1", "EMP001"),
    ("WB-20240604-007", "TikTok Shop", "tallowcream",       "4", "EMP003"),
    ("WB-20240604-008", "Shopee",      "tallowdaycream",    "2", "EMP002"),
    ("WB-20240605-009", "Shopify",     "hairdensityspray",  "3", "EMP001"),
    ("WB-20240605-010", "Lazada",      "tallowcleanser",    "1", "EMP003"),
]

PLATFORMS = ["Shopee", "Shopify", "Lazada", "TikTok Shop"]


class RTSRecordProxyModel(QSortFilterProxyModel):
    """Filters rows by SKU substring and exact Platform match simultaneously."""
    def __init__(self):
        super().__init__()
        self._sku_filter = ""
        self._platform_filter = ""

    def set_sku_filter(self, text):
        self._sku_filter = text.strip().lower()
        self.invalidateFilter()

    def set_platform_filter(self, platform):
        self._platform_filter = platform
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        platform_val = (model.index(source_row, 1, source_parent).data() or "").strip()
        sku_val      = (model.index(source_row, 2, source_parent).data() or "").lower()

        sku_ok      = self._sku_filter in sku_val if self._sku_filter else True
        platform_ok = platform_val == self._platform_filter if self._platform_filter else True
        return sku_ok and platform_ok


class AddRecordDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        self.setWindowTitle("Add Record")
        self.setModal(True)
        self.setFixedSize(550, 520)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def setup_ui(self):
<<<<<<< HEAD
        """Assembles internal containment frames, structures spacing, and applies drop shadow effects."""
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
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

<<<<<<< HEAD
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)          # How soft/spread out the shadow is
        shadow.setXOffset(0)              # Center the shadow horizontally
        shadow.setYOffset(4)              # Push the shadow slightly downward for a natural hang
        shadow.setColor(QColor(0, 0, 0, 180)) # Dark black shadow with a smooth alpha opacity
        wrapper.setGraphicsEffect(shadow)

        # Title Headings Configuration
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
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
<<<<<<< HEAD
        """Initializes style sheets and aggregates input selectors for item attributes with layout constraints."""
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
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

<<<<<<< HEAD
        # 1. Waybill Number Element (Alphanumeric Lock)
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
        waybill_label = QLabel("Waybill Number")
        waybill_label.setStyleSheet(label_css)
        self.waybill_input = QLineEdit()
        self.waybill_input.setPlaceholderText("Enter Alphanumeric Tracking Reference Number")
        self.waybill_input.setStyleSheet(input_css)
        
        # Regex format constraint string rule
        waybill_regex = QRegularExpression(r"^[a-zA-Z0-9\s\-]*$")
        self.waybill_input.setValidator(QRegularExpressionValidator(waybill_regex, self))
        
        form_layout.addWidget(waybill_label)
        form_layout.addWidget(self.waybill_input)

<<<<<<< HEAD
        # 2. E-Commerce Channel Platform Dropdown
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
        platform_label = QLabel("Platform")
        platform_label.setStyleSheet(label_css)
        self.platform_dropdown = QComboBox()
        self.platform_dropdown.addItems(["Choose E-Commerce Platform"] + PLATFORMS)
        self.platform_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(platform_label)
        form_layout.addWidget(self.platform_dropdown)

<<<<<<< HEAD
        # 3. Product SKU Code Selection Dropdown
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
        sku_label = QLabel("SKU")
        sku_label.setStyleSheet(label_css)
        self.sku_dropdown = QComboBox()
        self.sku_dropdown.addItems(["Choose Product SKU", "hairdensityspray", "tallowcleanser", "tallowcream", "tallowdaycream"])
        self.sku_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(sku_label)
        form_layout.addWidget(self.sku_dropdown)

<<<<<<< HEAD
        # 4. Unit Item Allocation Count Box (Positive Integer Validation)
=======
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
        qty_label = QLabel("Quantity")
        qty_label.setStyleSheet(label_css)
        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Enter Returned Product Item Quantity (Numbers Only)")
        self.qty_input.setStyleSheet(input_css)
        # Prevents negative values or trailing characters, boundary locks from 1 to 999999
        self.qty_input.setValidator(QIntValidator(1, 999999, self))
        form_layout.addWidget(qty_label)
        form_layout.addWidget(self.qty_input)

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
<<<<<<< HEAD
        """Mandates all fields are answered with complete metrics before allowing saving choices."""
        waybill = self.waybill_input.text().strip()
=======
        waybill  = self.waybill_input.text().strip()
>>>>>>> d47311a1693d7d3990798b78c7f9627d49f05fc6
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
        """Helper handler context to print alert configuration popups to screen workspace layout views."""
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
            "waybill":  self.waybill_input.text().strip(),
            "platform": self.platform_dropdown.currentText(),
            "sku":      self.sku_dropdown.currentText(),
            "qty":      self.qty_input.text().strip()
        }


class RTSRecordPage(QWidget):
    record_added = Signal(str)

    def __init__(self, current_user="admin"):
        super().__init__()
        self.current_user = current_user
        self.setup_base_layouts()
        self.setup_data_table()
        self.load_dummy_data()

    def setup_base_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        # SKU search bar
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

        self.sku_search = QLineEdit()
        self.sku_search.setPlaceholderText("Search by SKU...")
        self.sku_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.sku_search.textChanged.connect(self._on_sku_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.sku_search)
        control_layout.addWidget(search_container, stretch=3)

        # Platform filter dropdown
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

        # Add Record button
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

    def setup_data_table(self):
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Waybill Number", "Platform", "SKU", "Quantity", "Employee ID"])

        self.proxy_model = RTSRecordProxyModel()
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
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.main_layout.addWidget(self.table)

    def load_dummy_data(self):
        for waybill, platform, sku, qty, emp in DUMMY_RECORDS:
            self.table_model.appendRow([
                QStandardItem(waybill),
                QStandardItem(platform),
                QStandardItem(sku),
                QStandardItem(qty),
                QStandardItem(emp),
            ])

    def _on_sku_changed(self, text):
        self.proxy_model.set_sku_filter(text)

    def _on_platform_changed(self, index):
        selected = self.platform_filter.currentText()
        self.proxy_model.set_platform_filter("" if selected == "All Platforms" else selected)

    def handle_add_record_popup(self):
        dialog = AddRecordDialog(self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(
                main_geo.center().x() - (dialog.width() // 2),
                main_geo.center().y() - (dialog.height() // 2)
            )
        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()

            # TODO: Backend Database Integration Hooks
            # payload = {"waybill": data["waybill"], "platform": data["platform"], "sku": data["sku"], "qty": int(data["qty"]), "logger": self.current_user}
            # requests.post("http://127.0.0.1:8000/system/rts/add-record", json=payload)

            self.table_model.appendRow([
                QStandardItem(data["waybill"]),
                QStandardItem(data["platform"]),
                QStandardItem(data["sku"]),
                QStandardItem(data["qty"]),
                QStandardItem(self.current_user),
            ])
            self.record_added.emit(data["waybill"])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = RTSRecordPage(current_user="EmpAdminTest")
    window.show()
    sys.exit(app.exec())
