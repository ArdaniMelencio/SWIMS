import sys
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, 
    QTableView, QHeaderView, QAbstractItemView, QApplication, QDialog, 
    QComboBox, QMessageBox, QDateEdit, QGraphicsDropShadowEffect, QListView
)
from PySide6.QtCore import Qt, QDate, QRegularExpression, QSortFilterProxyModel
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QRegularExpressionValidator, QColor
from frontend.services.service_container import ServiceContainer
from frontend.core.session import session

class RTSStatusCombinedProxyModel(QSortFilterProxyModel):
    """
    Custom filter engine managing dual-input routing constraints simultaneously.
    
    Filters table data matching an exact Status string dropdown criteria, 
    while running a comprehensive text lookup pattern over all columns.
    """
    def __init__(self):
        super().__init__()
        self._global_search_text = ""
        self._status_filter = ""

    def set_global_search(self, text):
        self._global_search_text = text.strip().lower()
        self.invalidateFilter()

    def set_status_filter(self, status):
        self._status_filter = status.strip()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        
        # 1. Exact Dropdown Status Match Check (Column index 4)
        if self._status_filter and self._status_filter != "All Statuses":
            status_val = (model.index(source_row, 4, source_parent).data() or "").strip()
            if status_val != self._status_filter:
                return False

        # 2. Global Keystroke Search Evaluation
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


class UpdateStatusDialog(QDialog):
    """
    Modal Dialog frame for adjusting processing status fields for active return transactions.
    """
    def __init__(self, available_waybills, parent=None):
        super().__init__(parent)
        self.available_waybills = available_waybills
        self.setup_window_properties()
        self.setup_ui()

    def setup_window_properties(self):
        self.setWindowTitle("Update Record")
        self.setModal(True)
        self.setFixedSize(550, 530)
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
        wrapper_layout.setSpacing(15)
        wrapper_layout.setAlignment(Qt.AlignTop)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)  
        shadow.setXOffset(0)      
        shadow.setYOffset(4)      
        shadow.setColor(QColor(0, 0, 0, 180)) 
        wrapper.setGraphicsEffect(shadow)

        header_bar = QLabel("Update RTS Status")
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
        form_layout.setSpacing(12)

        input_css = """
            QLineEdit, QComboBox, QDateEdit {
                background-color: #242424; border: 1px solid #3a3a3a; border-radius: 6px;
                color: #ffffff; padding: 8px 12px; font-size: 14px; min-height: 20px;
            }
            QLineEdit:focus, QComboBox:focus, QDateEdit:focus { border: 1px solid #fda528; }
            QComboBox::drop-down, QDateEdit::drop-down { border: none; padding-right: 10px; }
            QComboBox::down-arrow, QDateEdit::down-arrow { image: url(frontend/assets/dropdown.svg); width: 12px; height: 12px; }
            QAbstractItemView, QCalendarWidget QWidget {
                background-color: #242424; color: #ffffff; border: 1px solid #3a3a3a;
                selection-background-color: #A38A53; selection-color: white;
            }
        """
        label_css = "QLabel { color: #E3E3E3; font-size: 14px; font-weight: bold; border: none; }"

        waybill_label = QLabel("Select Waybill Number")
        waybill_label.setStyleSheet(label_css)
        self.waybill_dropdown = QComboBox()
        self.waybill_dropdown.addItem("Choose Waybill to Update")
        self.waybill_dropdown.addItems(self.available_waybills)
        self.waybill_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(waybill_label)
        form_layout.addWidget(self.waybill_dropdown)

        reason_label = QLabel("Reason of Return")
        reason_label.setStyleSheet(label_css)
        self.reason_input = QLineEdit()
        self.reason_input.setPlaceholderText("Enter reason description details")
        self.reason_input.setStyleSheet(input_css)
        reason_regex = QRegularExpression(r"^[a-zA-Z0-9\s\,\.\-]*$")
        self.reason_input.setValidator(QRegularExpressionValidator(reason_regex, self))
        form_layout.addWidget(reason_label)
        form_layout.addWidget(self.reason_input)

        received_label = QLabel("Received Date")
        received_label.setStyleSheet(label_css)
        self.received_date_edit = QDateEdit()
        self.received_date_edit.setCalendarPopup(True)
        self.received_date_edit.setDate(QDate.currentDate())
        self.received_date_edit.setDisplayFormat("yyyy-MM-dd")
        self.received_date_edit.setStyleSheet(input_css)
        form_layout.addWidget(received_label)
        form_layout.addWidget(self.received_date_edit)

        call_label = QLabel("Call Date (Optional)")
        call_label.setStyleSheet(label_css)
        form_layout.addWidget(call_label)

        call_row_layout = QHBoxLayout()
        call_row_layout.setSpacing(15)

        self.call_date_edit = QDateEdit()
        self.call_date_edit.setCalendarPopup(True)
        self.call_date_edit.setDate(QDate.currentDate())
        self.call_date_edit.setDisplayFormat("yyyy-MM-dd")
        self.call_date_edit.setStyleSheet(input_css)
       
        self.no_call_checkbox = QComboBox()
        self.no_call_checkbox.addItems(["Include Call Date", "No Call Done"])
        self.no_call_checkbox.setStyleSheet(input_css)
        self.no_call_checkbox.currentIndexChanged.connect(self.toggle_call_date_field)

        call_row_layout.addWidget(self.call_date_edit, stretch=1)
        call_row_layout.addWidget(self.no_call_checkbox, stretch=1)
        form_layout.addLayout(call_row_layout)

        status_label = QLabel("Status")
        status_label.setStyleSheet(label_css)
        self.status_dropdown = QComboBox()
        self.status_dropdown.addItems(["Choose Status", "Pending", "Processing", "Completed", "RTS Settled"])
        self.status_dropdown.setStyleSheet(input_css)
        form_layout.addWidget(status_label)
        form_layout.addWidget(self.status_dropdown)

        return form_layout

    def build_action_controls(self):
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(25, 5, 25, 0)
        btn_layout.setSpacing(15)

        save_btn = QPushButton("SAVE CHANGES")
        save_btn.setCursor(Qt.PointingHandCursor)
        save_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #121212; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        save_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton { background-color: #e67e22; color: #ffffff; font-weight: bold; font-size: 14px; padding: 10px; border-radius: 6px; border: none; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(cancel_btn)
        return btn_layout

    def toggle_call_date_field(self, index):
        if index == 1:
            self.call_date_edit.setDisabled(True)
            self.call_date_edit.setStyleSheet("""
                background-color: #1e1e1e; color: #666666; border: 1px solid #2a2a2a; border-radius: 6px; padding: 8px 12px;
            """)
        else:
            self.call_date_edit.setEnabled(True)
            self.call_date_edit.setStyleSheet("""
                background-color: #242424; border: 1px solid #3a3a3a; border-radius: 6px; color: #ffffff; padding: 8px 12px; font-size: 14px;
            """)

    def validate_and_accept(self):
        waybill = self.waybill_dropdown.currentText()
        reason = self.reason_input.text().strip()
        status = self.status_dropdown.currentText()

        if waybill == "Choose Waybill to Update" or not reason or status == "Choose Status":
            error_msg = QMessageBox(self)
            error_msg.setIcon(QMessageBox.Warning)
            error_msg.setWindowTitle("Incomplete Data")
            error_msg.setText("Please fill out all required text fields before saving.")
            error_msg.setStyleSheet("""
                QMessageBox { background-color: #1a1a1a; } QLabel { color: #ffffff; font-size: 14px; }
                QPushButton { background-color: #fda528; color: #121212; padding: 5px 15px; border-radius: 4px; }
            """)
            error_msg.exec()
            return
        self.accept()

    def get_form_data(self):
        received_str = self.received_date_edit.date().toString("yyyy-MM-dd")
        if self.no_call_checkbox.currentIndex() == 1:
            call_str = "N/A"
        else:
            call_str = self.call_date_edit.date().toString("yyyy-MM-dd")
            
        return {
            "waybill": self.waybill_dropdown.currentText(),
            "reason": self.reason_input.text().strip(),
            "received": received_str,
            "call_date": call_str,
            "status": self.status_dropdown.currentText()
        }


class RTSStatusPage(QWidget):
    """Dashboard view layout monitoring current return states and logging process updates."""
    def __init__(self, services):
        super().__init__()
        self.services = services
        self.setup_table_properties()
        self.setup_base_layouts()
        self.load_data()

    def setup_base_layouts(self):
        """Initializes structural display panels and mounts filtering bars."""
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)
        
        # Global multi-column search box container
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
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search Waybill, Reason, Status....")
        self.search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.search_input.textChanged.connect(self._on_search_changed)
       
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.search_input)
        # FIXED: Set stretch to 3 matching rts record page dimensions exactly
        control_layout.addWidget(search_container, stretch=3)
        
        # FIXED: Grouping Filter Dropdown Selector matching RTSRecord options style
        self.status_filter = QComboBox()
        self.status_filter.setView(QListView())
        self.status_filter.addItem("All Statuses")
        self.status_filter.addItems(["Pending", "Processing", "Completed", "RTS Settled"])
        self.status_filter.setStyleSheet("""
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
        self.status_filter.currentIndexChanged.connect(self._on_status_filter_changed)
        control_layout.addWidget(self.status_filter, stretch=1)
        
        # Popup Configuration Update Selector Button
        action_btn = QPushButton("+ Update Record")
        action_btn.setCursor(Qt.PointingHandCursor)
        action_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #E3E3E3; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: bold; font-family: Verdana, sans-serif; }
            QPushButton:hover { background-color: #FFB64F; } QPushButton:pressed { background-color: #1f1f1f; }
        """)
        action_btn.clicked.connect(self.handle_update_popup)
        control_layout.addWidget(action_btn, stretch=1)
        
        self.main_layout.addLayout(control_layout)
        self.main_layout.addWidget(self.table) 

    def setup_table_properties(self):
        """Constructs standardized presentation grids and updates column metrics with search proxy."""
        self.table = QTableView()
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels([
            "Waybill Number", "Reason of Return", "Received Date", "Call Date", "Status", "Employee ID"
        ])
        
        # FIXED: Hooked custom pipeline tracking proxy engine cleanly
        self.proxy_model = RTSStatusCombinedProxyModel()
        self.proxy_model.setSourceModel(self.table_model)
        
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

    def _on_search_changed(self, text):
        self.proxy_model.set_global_search(text)

    def _on_status_filter_changed(self, index):
        selected = self.status_filter.currentText()
        self.proxy_model.set_status_filter("" if selected == "All Statuses" else selected)

    def add_new_waybill_placeholder(self, waybill_num):
        new_row = [
            QStandardItem(waybill_num),
            QStandardItem(""),
            QStandardItem(""),
            QStandardItem(""),
            QStandardItem("Pending Update"),
            QStandardItem()
        ]
        self.table_model.appendRow(new_row)

    def handle_update_popup(self):
        waybills_in_table = []
        for row in range(self.table_model.rowCount()):
            item = self.table_model.item(row, 0)
            if item and item.text():
                waybills_in_table.append(item.text())

        dialog = UpdateStatusDialog(waybills_in_table, self)
       
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(
                main_geo.center().x() - (dialog.width() // 2),
                main_geo.center().y() - (dialog.height() // 2)
            )

        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            payload = {
                "waybill_number": data["waybill"],
                "reason_of_return": data["reason"],
                "received_date": data["received"],
                "call_date": data["call_date"],
                "status": data["status"],
                "employee_id": session.employee_id
            }

            self.services.rts_management.update_rts_status(payload)

            self.load_data()
        
    def load_data(self):
        self.table_model.setRowCount(0)

        records = self.services.rts_management.get_rts_status()

        for record in records:
            row = [
                QStandardItem(str(record["waybill_number"])),
                QStandardItem(str(record["reason_of_return"])),
                QStandardItem(str(record["received_date"])),
                QStandardItem(str(record["call_date"])),
                QStandardItem(str(record["status"])),
                QStandardItem(str(record["employee_id"]))
            ]

            self.table_model.appendRow(row)   
            


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    services = ServiceContainer(session)
    window = RTSStatusPage(services=services)
    window.show()
    sys.exit(app.exec())