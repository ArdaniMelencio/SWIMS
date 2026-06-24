from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit,
    QComboBox, QListView, QTableView, QHeaderView, QAbstractItemView
)
from PySide6.QtCore import Qt, QEvent, QSortFilterProxyModel, Signal
from PySide6.QtGui import QPixmap, QShowEvent, QStandardItemModel, QStandardItem


ACTION_LABELS = {
    "stock_in":         "Stock In",
    "stock_out":        "Stock Out",
    "stock_pull":       "Stock Pull",
    "return_to_seller": "RTS",
    "create":           "Add Record",
    "update":           "Update Record",
}

ACTION_FILTER_OPTIONS = ["All Actions", "Stock In", "Stock Out", "Stock Pull", "RTS", "Add Record", "Update Record"]


class AuditProxyModel(QSortFilterProxyModel):
    def __init__(self):
        super().__init__()
        self._search_query = ""
        self._action_filter = ""

    def set_search_query(self, text):
        self._search_query = text.strip().lower()
        self.invalidateFilter()

    def set_action_filter(self, action):
        self._action_filter = "" if action == "All Actions" else action
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        emp_id_val = (model.index(source_row, 0, source_parent).data() or "").lower()
        sku_val    = (model.index(source_row, 3, source_parent).data() or "").lower()
        action_val = (model.index(source_row, 2, source_parent).data() or "")

        if self._search_query:
            if self._search_query not in emp_id_val and self._search_query not in sku_val:
                return False
        if self._action_filter:
            if action_val != self._action_filter:
                return False
        return True


class AuditLogsPage(QWidget):

    page_requested = Signal(str)

    def __init__(self, services=None):
        super().__init__()
        self.services = services

        self.setup_layouts()
        self.setup_table()

    def setup_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        top_bar = QHBoxLayout()

        self.back_btn = QPushButton("← Back")
        self.back_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        self.back_btn.setStyleSheet("""
            QPushButton {
                background-color: #1e1e1e; color: #E3E3E3; border: 1px solid #2a2a2a;
                padding: 8px 16px; border-radius: 6px; font-size: 14px; font-weight: bold;
            }
            QPushButton:hover { background-color: #242424; border-color: #fda528; }
        """)
        self.back_btn.clicked.connect(lambda: self.page_requested.emit("admin"))
        top_bar.addWidget(self.back_btn, alignment=Qt.AlignLeft) # pyright: ignore[reportAttributeAccessIssue]

        refresh_btn = QPushButton("↻ Refresh")
        refresh_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #fda528; color: #121212; border: none;
                padding: 8px 16px; border-radius: 6px; font-size: 14px; font-weight: bold;
            }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        refresh_btn.clicked.connect(self.load_audit_logs)
        top_bar.addWidget(refresh_btn, alignment=Qt.AlignRight) # pyright: ignore[reportAttributeAccessIssue]

        self.main_layout.addLayout(top_bar)

        filter_row = QHBoxLayout()
        filter_row.setSpacing(12)

        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget { background-color: #1e1e1e; border: 1px solid #2a2a2a; border-left: 3px solid #FFD8A1; border-radius: 5px; }
        """)
        search_inner = QHBoxLayout(search_container)
        search_inner.setContentsMargins(10, 0, 10, 0)

        search_icon = QLabel()
        search_icon.setFixedSize(16, 16)
        s_pix = QPixmap("frontend/assets/search_icon.svg")
        if not s_pix.isNull():
            search_icon.setPixmap(s_pix.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation)) # pyright: ignore[reportAttributeAccessIssue]
        search_icon.setStyleSheet("border: none; background: transparent;")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by Employee ID or SKU...")
        self.search_input.setStyleSheet(
            "background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;"
        )
        self.search_input.setFixedHeight(40)
        self.search_input.textChanged.connect(self._on_search_changed)

        search_inner.addWidget(search_icon)
        search_inner.addWidget(self.search_input)

        self.action_dropdown = QComboBox()
        self.action_dropdown.setView(QListView())
        self.action_dropdown.addItems(ACTION_FILTER_OPTIONS)
        self.action_dropdown.setFixedHeight(42)
        self.action_dropdown.setMinimumWidth(180)
        self.action_dropdown.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        self.action_dropdown.setStyleSheet("""
            QComboBox {
                background-color: #1e1e1e; border: 1px solid #2a2a2a; border-radius: 5px;
                color: #E3E3E3; font-size: 14px; padding: 0px 14px;
            }
            QComboBox:hover { border-color: #fda528; }
            QComboBox::drop-down { border: none; padding-right: 10px; }
            QAbstractItemView {
                background-color: #1e1e1e; color: #E3E3E3; border: 1px solid #2a2a2a;
                selection-background-color: #A38A53;
            }
        """)
        self.action_dropdown.currentTextChanged.connect(self._on_action_filter_changed)

        filter_row.addWidget(search_container, stretch=1)
        filter_row.addWidget(self.action_dropdown)
        self.main_layout.addLayout(filter_row)

    def setup_table(self):
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels([
            "Employee ID", "Employee Name", "Action", "SKU / Waybill", "Quantity", "Date & Time"
        ])

        self.proxy_model = AuditProxyModel()
        self.proxy_model.setSourceModel(self.table_model)

        self.table = QTableView()
        self.table.setModel(self.proxy_model)

        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers) # pyright: ignore[reportAttributeAccessIssue]
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows) # pyright: ignore[reportAttributeAccessIssue]
        self.table.setShowGrid(True)
        self.table.verticalHeader().setDefaultSectionSize(48)
        self.table.verticalHeader().setVisible(False)

        self.table.setStyleSheet("""
            QTableView {
                background-color: #1e1e1e; border: 1px solid #2a2a2a;
                gridline-color: #2a2a2a; border-radius: 12px; color: #E3E3E3; font-size: 14px;
            }
            QHeaderView::section {
                background-color: #A38A53; color: #ffffff; padding: 12px;
                font-weight: bold; font-size: 14px; border: 1px solid #2a2a2a;
            }
            QHeaderView::section:horizontal:first { border-top-left-radius: 10px; }
            QHeaderView::section:horizontal:last  { border-top-right-radius: 10px; }
            QTableView::item:selected { background-color: #2a2a2a; }
        """)

        header = self.table.horizontalHeader()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(0, QHeaderView.Interactive) # pyright: ignore[reportAttributeAccessIssue]
        header.setSectionResizeMode(1, QHeaderView.Stretch) # pyright: ignore[reportAttributeAccessIssue]
        header.setSectionResizeMode(2, QHeaderView.Interactive) # pyright: ignore[reportAttributeAccessIssue]
        header.setSectionResizeMode(3, QHeaderView.Stretch) # pyright: ignore[reportAttributeAccessIssue]
        header.setSectionResizeMode(4, QHeaderView.Interactive) # pyright: ignore[reportAttributeAccessIssue]
        header.setSectionResizeMode(5, QHeaderView.Stretch) # pyright: ignore[reportAttributeAccessIssue]

        self.table.setColumnWidth(0, 140)
        self.table.setColumnWidth(2, 120)
        self.table.setColumnWidth(4, 110)

        self.main_layout.addWidget(self.table)

    def _on_search_changed(self, text):
        self.proxy_model.set_search_query(text)

    def _on_action_filter_changed(self, action):
        self.proxy_model.set_action_filter(action)

    def showEvent(self, event: QShowEvent):
        super().showEvent(event)
        self.load_audit_logs()

    def load_audit_logs(self):
        if not self.services:
            return

        self.table_model.removeRows(0, self.table_model.rowCount())

        try:
            logs = self.services.admin_panel.get_audit_logs()
            for entry in logs:
                action_raw = entry.get("action", "")
                action_label = ACTION_LABELS.get(action_raw, action_raw.replace("_", " ").title())

                self.table_model.appendRow([
                    QStandardItem(str(entry.get("employee_id", ""))),
                    QStandardItem(str(entry.get("employee_name", ""))),
                    QStandardItem(action_label), # type: ignore
                    QStandardItem(str(entry.get("sku", ""))),
                    QStandardItem(str(entry.get("quantity", ""))),
                    QStandardItem(str(entry.get("created_at", ""))),
                ])
        except Exception as e:
            print(f"[AUDIT] load_audit_logs error: {e}")
