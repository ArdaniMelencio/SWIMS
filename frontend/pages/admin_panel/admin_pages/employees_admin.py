import sys
from typing import Dict, Optional
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QDialog, QComboBox, 
    QMessageBox, QGraphicsDropShadowEffect, QListView, QFrame
)
from PySide6.QtCore import Qt, QSortFilterProxyModel, Signal, QSize
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QColor, QIcon
from requests import session

from frontend.services.service_container import ServiceContainer
from shared.schemas.employee_schema import CreateEmployee, DeleteEmployee


class EmployeeProxyModel(QSortFilterProxyModel):
    """
    Custom proxy model filtering live keystrokes across all employee attributes.
    """
    def __init__(self):
        super().__init__()
        self._search_query = ""

    def set_search_query(self, text):
        self._search_query = text.strip().lower()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        
        name_val  = (model.index(source_row, 0, source_parent).data() or "").lower()
        mail_val  = (model.index(source_row, 1, source_parent).data() or "").lower()
        phone_val = (model.index(source_row, 2, source_parent).data() or "").lower()
        id_val    = (model.index(source_row, 3, source_parent).data() or "").lower()
        perm_val  = (model.index(source_row, 4, source_parent).data() or "").lower()

        if self._search_query:
            return (
                (self._search_query in name_val) or
                (self._search_query in mail_val) or
                (self._search_query in phone_val) or
                (self._search_query in id_val) or
                (self._search_query in perm_val)
            )
        return True


class AddEmployeeDialog(QDialog):
    """
    Modal interface window managing user profiles and security access clearings.
    """
    def __init__(self, parent=None, initial_data : Dict = {}):
        super().__init__(parent)
        self.initial_data = initial_data
        self.setup_window_properties()
        self.setup_ui()
        self.setStyleSheet(self.get_warehouse_dialog_qss())

        if self.initial_data:
            self.prepopulate_fields()

    def setup_window_properties(self):
        self.setWindowTitle("Employee Profile")
        self.setObjectName("Dialog")
        self.setModal(True)
        height = 450 if self.initial_data else 660
        self.setFixedSize(550, height)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint) # pyright: ignore[reportAttributeAccessIssue]
        self.setAttribute(Qt.WA_TranslucentBackground) # pyright: ignore[reportAttributeAccessIssue]

    def get_warehouse_dialog_qss(self):
        return """
QDialog#Dialog{
    background-color: transparent;
}

QFrame#card{
    background-color: #121212;
    border: 1px solid rgb(55, 55, 55);
    border-radius: 12px;
}

QFrame#header_frame{
    background-color: #A38A53;

    border-top-left-radius: 12px;
    border-top-right-radius: 12px;

    border-bottom-left-radius: 0px;
    border-bottom-right-radius: 0px;
}

QFrame#body {
    background-color: #121212;

    border-bottom-left-radius: 12px;
    border-bottom-right-radius: 12px;
}

QLabel#title_2 {
    color: #F4F4F4;
    font-size: 20px;
    font-weight: 700;
}

QLabel {
    color: #F4F4F4;
    font-size: 14px;
    font-weight: 700;
}

QLineEdit {
    min-height: 40px;
    max-height: 40px;

    background-color: #1E1E1E;
    color: #F4F4F4;

    border: 1px solid #2E2E2E;
    border-left: 3px solid #fda528;
    border-radius: 6px;

    padding-left: 12px;
    padding-right: 12px;

    font-size: 14px;
}

QLineEdit:focus {
    border: 1px solid #fda528;
    border-left: 3px solid #fda528;
}

QComboBox {
    min-height: 40px;
    max-height: 40px;

    background-color: #1E1E1E;
    color: #F4F4F4;

    border: 1px solid #2E2E2E;
    border-left: 3px solid #fda528;
    border-radius: 6px;

    padding-left: 12px;
    padding-right: 32px;

    font-size: 14px;
}

QComboBox:hover {
    border: 1px solid #fda528;
    border-left: 3px solid #fda528;
}

QComboBox::drop-down {
    border: none;
    width: 32px;
    background: transparent;
}

QComboBox::down-arrow {
    image: url(frontend/assets/dropdown.svg);
    width: 12px;
    height: 12px;
}

QComboBox QAbstractItemView {
    background-color: #1E1E1E;
    color: #F4F4F4;
    border: 1px solid #2E2E2E;
    selection-background-color: #A38A53;
    selection-color: white;
    font-size: 14px;
}

QPushButton#save_btn {
    min-width: 100px;
    max-width: 100px;

    min-height: 42px;
    max-height: 42px;

    background-color: #fda528;
    color: #121212;

    border: 1px solid #fda528;
    border-radius: 6px;

    font-size: 14px;
    font-weight: 600;
}

QPushButton#save_btn:hover {
    background-color: #ffb84d;
    border: 1px solid #ffb84d;
}

QPushButton#save_btn:pressed {
    background-color: #ffc978;
    border: 1px solid #ffc978;
}

QPushButton#cancel_btn {
    min-width: 100px;
    max-width: 100px;

    min-height: 42px;
    max-height: 42px;

    background-color: rgb(157, 157, 157);
    color: #121212;

    border: 1px solid #3A3A3A;
    border-radius: 6px;

    font-size: 14px;
    font-weight: 600;
}

QPushButton#cancel_btn:hover {
    background-color: rgb(138, 138, 138);
    color: #F4F4F4;

    border: 1px solid #5A5A5A;
}

QPushButton#cancel_btn:pressed {
    background-color: rgb(113, 113, 113);
    color: #F4F4F4;

    border: 1px solid #5A5A5A;
}

QFrame#frame_2{
    background-color: #A38A53; 
    border-radius: 12px;
}
"""

    def setup_ui(self):
        dialog_layout = QVBoxLayout(self)
        dialog_layout.setContentsMargins(10, 10, 10, 10)

        card = QFrame()
        card.setObjectName("card")

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 180))
        card.setGraphicsEffect(shadow)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)

        header_frame = QFrame()
        header_frame.setObjectName("header_frame")
        header_frame.setFixedHeight(60)

        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(0)

        title_text = "Edit Employee Details" if self.initial_data else "Add New Employee"

        header_bar = QLabel(title_text)
        header_bar.setObjectName("title_2")
        header_bar.setAlignment(Qt.AlignCenter) # pyright: ignore[reportAttributeAccessIssue]

        header_layout.addWidget(header_bar)

        body = QFrame()
        body.setObjectName("body")

        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(30, 20, 30, 30)
        body_layout.setSpacing(15)

        body_layout.addLayout(self.build_form_layout())
        body_layout.addLayout(self.build_button_layout())

        card_layout.addWidget(header_frame)
        card_layout.addWidget(body)

        dialog_layout.addWidget(card)

    def build_form_layout(self):
        form_layout = QVBoxLayout()
        form_layout.setContentsMargins(0, 0, 0, 0)
        form_layout.setSpacing(18)

        name_label = QLabel("Full Name")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter employee full name")

        form_layout.addWidget(name_label)
        form_layout.addWidget(self.name_input)

        email_label = QLabel("Email Address")
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("name@example.com")

        form_layout.addWidget(email_label)
        form_layout.addWidget(self.email_input)

        phone_label = QLabel("Phone Number")
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Enter phone number")

        form_layout.addWidget(phone_label)
        form_layout.addWidget(self.phone_input)

        if not self.initial_data:
            id_label = QLabel("Employee ID")
            self.id_input = QLineEdit()
            self.id_input.setPlaceholderText("Enter employee ID")

            form_layout.addWidget(id_label)
            form_layout.addWidget(self.id_input)

            perm_label = QLabel("Permission Level")
            self.perm_dropdown = QComboBox()
            self.perm_dropdown.setView(QListView())
            self.perm_dropdown.addItems(["Choose Permission Level", "Employee", "Admin"])

            form_layout.addWidget(perm_label)
            form_layout.addWidget(self.perm_dropdown)

            pass_label = QLabel("Account Password")
            self.pass_input = QLineEdit()
            self.pass_input.setEchoMode(QLineEdit.Password)
            self.pass_input.setPlaceholderText("Enter account access password")

            form_layout.addWidget(pass_label)
            form_layout.addWidget(self.pass_input)

        return form_layout

    def build_button_layout(self):
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(0, 10, 0, 0)
        btn_layout.setSpacing(6)

        action_text = "SAVE CHANGES" if self.initial_data else "SAVE"

        save_btn = QPushButton(action_text)
        save_btn.setObjectName("save_btn")
        save_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        save_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setObjectName("cancel_btn")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(cancel_btn)

        return btn_layout

    def prepopulate_fields(self):
        self.name_input.setText(self.initial_data["name"] )
        self.email_input.setText(self.initial_data["email"])
        self.phone_input.setText(self.initial_data["phone"])

    def validate_and_accept(self):
        if not self.name_input.text().strip() or not self.email_input.text().strip() or not self.phone_input.text().strip():
            QMessageBox.warning(self, "Invalid Entry Data", "All editable information fields must be answered before saving.")
            return
            
        if not self.initial_data:
            if self.id_input.text().strip() == "" or self.perm_dropdown.currentText() == "Choose Permission Level" or self.pass_input.text() == "":
                QMessageBox.warning(self, "Invalid Entry Data", "All validation fields must be answered before saving.")
                return
            
        self.accept()

    def get_form_data(self):
        data = {
            "name": self.name_input.text().strip(),
            "email": self.email_input.text().strip(),
            "phone": self.phone_input.text().strip(),
        }

        if not self.initial_data:
            data["id"] = self.id_input.text().strip()
            data["permission"] = self.perm_dropdown.currentText()
            data["password"] = self.pass_input.text()

        return data


class EmployeesPage(QWidget):
    """
    Administrative workplace module showing system accounts and control vectors.
    """
    page_requested = Signal(str)

    def __init__(self, services : ServiceContainer, current_user="admin"):
        super().__init__()
        self.services : ServiceContainer = services
        self.central_user_session = current_user
        
        self.setup_layouts()
        self.setup_table()
        self.load_debug_row()

        for employee in self.services.admin_panel.get_all_employees():
            self.add_employee_row(employee["name"], employee["email"], employee["contact"], employee["id"])
            
    def setup_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        top_navigation_bar = QHBoxLayout()
        
        self.back_btn = QPushButton("← Back")
        self.back_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        self.back_btn.setStyleSheet("""
            QPushButton { background-color: #242424; color: #ffffff; border: 1px solid #3a3a3a; padding: 8px 16px; border-radius: 6px; font-weight: bold; }
            QPushButton:hover { background-color: #2e2e2e; border-color: #fda528; }
        """)
        self.back_btn.clicked.connect(lambda: self.page_requested.emit("admin"))
        top_navigation_bar.addWidget(self.back_btn, alignment=Qt.AlignLeft) # pyright: ignore[reportAttributeAccessIssue]
        
        add_emp_btn = QPushButton("+ Add Employee")
        add_emp_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        add_emp_btn.setStyleSheet("""
            QPushButton { background-color: #fda528; color: #121212; border: none; padding: 8px 16px; border-radius: 6px; font-size: 14px; font-weight: bold; }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        add_emp_btn.clicked.connect(self.handle_add_employee_popup)
        top_navigation_bar.addWidget(add_emp_btn, alignment=Qt.AlignRight) # pyright: ignore[reportAttributeAccessIssue]
        
        self.main_layout.addLayout(top_navigation_bar)

        control_layout = QHBoxLayout()
        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget { background-color: #1e1e1e; border: 1px solid #2a2a2a; border-left: 3px solid #FFD8A1; border-radius: 5px; }
        """)
        search_inner_layout = QHBoxLayout(search_container)
        search_inner_layout.setContentsMargins(10, 0, 10, 0)
        
        search_icon = QLabel()
        search_icon.setFixedSize(16, 16)
        s_pix = QPixmap("frontend/assets/search_icon.svg")
        if not s_pix.isNull():
            search_icon.setPixmap(s_pix.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        search_icon.setStyleSheet("border: none; background: transparent;")

        self.mixed_text_search = QLineEdit()
        self.mixed_text_search.setPlaceholderText("Search Name, Email, Phone, Employee ID, or Permission...")
        self.mixed_text_search.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        self.mixed_text_search.setFixedHeight(40)
        self.mixed_text_search.textChanged.connect(self._on_search_query_changed)

        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.mixed_text_search)
        control_layout.addWidget(search_container)
        self.main_layout.addLayout(control_layout)

    def setup_table(self):
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["Employee ID", "Name", "Email", "Phone Number", "Permission", "Actions"])
        
        self.proxy_model = EmployeeProxyModel()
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
        header.setStretchLastSection(False)
        
        header.setSectionResizeMode(0, QHeaderView.Interactive)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.Interactive)
        header.setSectionResizeMode(4, QHeaderView.Interactive)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        
        self.table.setColumnWidth(0, 120)
        self.table.setColumnWidth(3, 140)
        self.table.setColumnWidth(4, 120)
    
        header.setMinimumSectionSize(110) 

        self.main_layout.addWidget(self.table)

    def load_debug_row(self):
        pass

    def add_employee_row(self, name, email, phone, emp_id):
        row_idx = self.table_model.rowCount()
        
        self.table_model.appendRow([
            QStandardItem(emp_id),
            QStandardItem(name),
            QStandardItem(email),
            QStandardItem(phone),
            QStandardItem("") 
        ])

        actions_container = QWidget()
        actions_container.setAttribute(Qt.WA_TranslucentBackground)
        actions_layout = QHBoxLayout(actions_container)
        actions_layout.setContentsMargins(10, 0, 10, 0)
        actions_layout.setSpacing(15)

        edit_pixmap = QPixmap("frontend/assets/edit_icon.svg")
        edit_wrapper = QIcon(edit_pixmap) if not edit_pixmap.isNull() else QIcon()
        delete_pixmap = QPixmap("frontend/assets/delete_icon.svg")
        delete_wrapper = QIcon(delete_pixmap) if not delete_pixmap.isNull() else QIcon()
        edit_btn = QPushButton()
        edit_btn.setIcon(edit_wrapper)
        edit_btn.setIconSize(QSize(18, 18))
        edit_btn.setCursor(Qt.PointingHandCursor)
        edit_btn.setStyleSheet("background: transparent; border: none;")
        
        delete_btn = QPushButton()
        delete_btn.setIcon(delete_wrapper)
        delete_btn.setIconSize(QSize(18, 18))
        delete_btn.setCursor(Qt.PointingHandCursor)
        delete_btn.setStyleSheet("background: transparent; border: none;")

        edit_btn.clicked.connect(lambda: self.handle_edit_row(emp_id))
        delete_btn.clicked.connect(lambda: self.handle_delete_row(emp_id))

        actions_layout.addWidget(edit_btn)
        actions_layout.addWidget(delete_btn)
        
        source_model_index = self.table_model.index(row_idx, 5)
        proxy_index = self.proxy_model.mapFromSource(source_model_index)
        self.table.setIndexWidget(proxy_index, actions_container)

    def _on_search_query_changed(self, text):
        self.proxy_model.set_search_query(text)
        self.rebind_all_action_widgets()

    def rebind_all_action_widgets(self):
        edit_pixmap = QPixmap("frontend/assets/edit_icon.svg")
        edit_icon = QIcon(edit_pixmap) if not edit_pixmap.isNull() else QIcon()
        delete_pixmap = QPixmap("frontend/assets/delete_icon.svg")
        delete_icon = QIcon(delete_pixmap) if not delete_pixmap.isNull() else QIcon()

        for row in range(self.table_model.rowCount()):
            emp_id = self.table_model.item(row, 0).text()
            source_index = self.table_model.index(row, 5)
            proxy_index = self.proxy_model.mapFromSource(source_index)

            if proxy_index.isValid():
                actions_container = QWidget()
                actions_container.setAttribute(Qt.WA_TranslucentBackground)
                actions_layout = QHBoxLayout(actions_container)
                actions_layout.setContentsMargins(10, 0, 10, 0)
                actions_layout.setSpacing(15)

                edit_btn = QPushButton()
                edit_btn.setIcon(edit_icon)
                edit_btn.setIconSize(QSize(18, 18))
                edit_btn.setCursor(Qt.PointingHandCursor)
                edit_btn.setStyleSheet("background: transparent; border: none;")

                delete_btn = QPushButton()
                delete_btn.setIcon(delete_icon)
                delete_btn.setIconSize(QSize(18, 18))
                delete_btn.setCursor(Qt.PointingHandCursor)
                delete_btn.setStyleSheet("background: transparent; border: none;")

                edit_btn.clicked.connect(lambda checked=False, e=emp_id: self.handle_edit_row(e))
                delete_btn.clicked.connect(lambda checked=False, e=emp_id: self.handle_delete_row(e))

                actions_layout.addWidget(edit_btn)
                actions_layout.addWidget(delete_btn)
                self.table.setIndexWidget(proxy_index, actions_container)

    def handle_add_employee_popup(self):
        dialog = AddEmployeeDialog(self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(main_geo.center().x() - (dialog.width() // 2), main_geo.center().y() - (dialog.height() // 2))

        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            self.services.admin_panel.add_employee(CreateEmployee(
                id = data["id"],
                name = data["name"],
                pwd_hash= data["password"],
                contact=data["phone"],
                email=data["email"],
                role_id=1 if data["permission"] == "Admin" else 2
            ).model_dump())
            
            self.add_employee_row(data["name"], data["email"], data["phone"], data["id"])

    def handle_edit_row(self, employee_id):
        target_row = -1
        for row in range(self.table_model.rowCount()):
            if self.table_model.item(row, 0).text() == employee_id:
                target_row = row
                break

        if target_row == -1:
            return

        current_data = {
            "id": self.table_model.item(target_row, 0).text(),
            "email": self.table_model.item(target_row, 1).text(),
            "phone": self.table_model.item(target_row, 2).text(),
            "name": self.table_model.item(target_row, 3).text(),
            "permission": self.table_model.item(target_row, 4).text()
        }

        dialog = AddEmployeeDialog(self, initial_data=current_data)
        if dialog.exec() == QDialog.Accepted:
            updated = dialog.get_form_data()
            
            self.services.admin_panel.edit_employee({
                "id":current_data["id"],
                "name":updated["name"],
                "email":updated["email"],
                "contact":updated["phone"]
            })
            
            self.table_model.item(target_row, 1).setText(updated["name"])
            self.table_model.item(target_row, 2).setText(updated["email"])
            self.table_model.item(target_row, 3).setText(updated["phone"])
            self.rebind_all_action_widgets()

    def handle_delete_row(self, employee_id : str):
        confirm = QMessageBox(self)
        confirm.setIcon(QMessageBox.Question)
        confirm.setWindowTitle("Confirm Removal")
        confirm.setText(f"Are you sure you want to delete Employee ID: {employee_id}?")
        confirm.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm.setStyleSheet("""
            QMessageBox { background-color: #1a1a1a; } QLabel { color: #ffffff; font-size: 14px; }
            QPushButton { background-color: #e67e22; color: #ffffff; padding: 5px 15px; border-radius: 4px; min-width: 65px; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        
        if confirm.exec() == QMessageBox.Yes:
            
            self.services.admin_panel.delete_employee(DeleteEmployee(
                id=employee_id).model_dump())
            
            for row in range(self.table_model.rowCount()):
                if self.table_model.item(row, 0).text() == employee_id:
                    self.table_model.removeRow(row)
                    break
            self.rebind_all_action_widgets()