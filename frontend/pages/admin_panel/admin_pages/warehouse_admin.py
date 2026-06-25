from PySide6.QtCore import Signal, Qt, QFile, QSize
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QDialog, QLineEdit, QComboBox,
    QMessageBox, QHBoxLayout, QPushButton, QLabel, QFrame,
    QHeaderView, QTableView, QAbstractItemView
)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QStandardItemModel, QStandardItem, QIcon, QCursor

from frontend.services.service_container import ServiceContainer
from shared.schemas.warehouse_schema import CreateWarehouse


class WarehousePage(QWidget):

    page_requested = Signal(str)

    def __init__(self, services : ServiceContainer):
        super().__init__()

        self.services = services

        self.next_warehouse_id = 2

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        

        layout.addWidget(self.load_ui(), 1)

    def load_ui(self):
        loader = QUiLoader()

        warehouse_ui = QFile("frontend/pages/inventory_management/ui/warehouse.ui")

        if not warehouse_ui.open(QFile.ReadOnly):
            QMessageBox.warning(self, "Error", "Could not open warehouse.ui")
            return QWidget()

        self.warehouse = loader.load(warehouse_ui, self)
        warehouse_ui.close()

        if self.warehouse is None:
            QMessageBox.warning(self, "Error", "Could not load warehouse.ui")
            return QWidget()

        if self.warehouse.layout():
            self.warehouse.layout().setAlignment(Qt.AlignTop)
            self.warehouse.layout().setContentsMargins(20, 20, 20, 20)
            self.warehouse.layout().setSpacing(12)

        self.set_table()
        self.set_button()

        return self.warehouse

    def set_table(self):
        self.warehouse_table = self.warehouse.findChild(QTableView, "warehousetable")

        if self.warehouse_table is None:
            print("warehousetable not found. Check objectName in Qt Designer.")
            return

        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels([
            "Warehouse ID",
            "Warehouse Address",
            "Warehouse Contact",
            "Status",
            "Capacity",
            "Action",
        ])


        self.warehouse_table.setModel(self.table_model)
        

        self.warehouse_table.verticalHeader().setVisible(False)
        self.warehouse_table.verticalHeader().setDefaultSectionSize(48)

        self.warehouse_table.horizontalHeader().setFixedHeight(40)
        self.warehouse_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.warehouse_table.setShowGrid(True)
        self.warehouse_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.warehouse_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.warehouse_table.setSelectionMode(QAbstractItemView.SingleSelection)

        self.load_warehouse_data()

    def load_warehouse_data(self):
        # TODO: replace with db query
        # handles read/select

        self.table_model.removeRows(0, self.table_model.rowCount()) 
        self.warehouses = []
        
        for warehouse in self.services.admin_panel.get_all_warehouses():
            self.append_table_rows(
                warehouse["id"],
                warehouse["address"],
                warehouse["contact"],
                warehouse["status"],
                str(warehouse["capacity"])
            )
             

    def append_table_rows(self, warehouse_ID, warehouse_address, contact, status, capacity):
        
        self.warehouses.append({
            "id":warehouse_ID,
            "address":warehouse_address,
            "contact":contact,
            "status":status,
            "capacity":capacity
        })
        
        
        row_items = [
            QStandardItem(str(warehouse_ID)),
            QStandardItem(warehouse_address),
            QStandardItem(contact),
            QStandardItem(status),
            QStandardItem(capacity),
            QStandardItem("")
        ]

        for item in row_items:
            item.setTextAlignment(Qt.AlignCenter)

        self.table_model.appendRow(row_items)

        row = self.table_model.rowCount() - 1
        self.button_actions(row, warehouse_ID)

    def set_button(self):
        self.add_btn = self.warehouse.findChild(QPushButton, "addwarehouse")
        self.back_btn = self.warehouse.findChild(QPushButton, "back_btn")

        if self.add_btn is None:
            print("addwarehouse button not found. Check objectName in Qt Designer.")
            return

        self.add_btn.clicked.connect(self.to_open_add_warehouse)
        
        self.back_btn.clicked.connect(
            lambda: self.page_requested.emit("admin")
        )

    def button_actions(self, row, warehouse_ID):
        action_widget = QWidget()
        action_layout = QHBoxLayout(action_widget)

        action_layout.setContentsMargins(0, 0, 0, 0)
        action_layout.setSpacing(8)
        action_layout.setAlignment(Qt.AlignCenter)

        edit_btn = QPushButton()
        delete_btn = QPushButton()

        edit_btn.setFixedSize(28, 28)
        delete_btn.setFixedSize(28, 28)

        edit_icon = QIcon("frontend/assets/edit_icon.svg")
        delete_icon = QIcon("frontend/assets/delete_icon.svg")

        if edit_icon.isNull():
            edit_btn.setText("✎")
        else:
            edit_btn.setIcon(edit_icon)

        if delete_icon.isNull():
            delete_btn.setText("🗑")
        else:
            delete_btn.setIcon(delete_icon)

        edit_btn.setToolTip("Edit Warehouse")
        delete_btn.setToolTip("Delete Warehouse")

        edit_btn.setCursor(QCursor(Qt.PointingHandCursor))
        delete_btn.setCursor(QCursor(Qt.PointingHandCursor))

        edit_btn.setIconSize(QSize(16, 16))
        delete_btn.setIconSize(QSize(16, 16))

        icon_button_style = """
        QPushButton {
            background-color: transparent;
            border: none;
        }

        QPushButton:hover {
            background-color: #2A2A2A;
            border-radius: 6px;
        }

        QPushButton:pressed {
            background-color: #333333;
            border-radius: 6px;
        }
        """

        edit_btn.setStyleSheet(icon_button_style)
        delete_btn.setStyleSheet(icon_button_style)

        edit_btn.clicked.connect(
            lambda checked=False, wid=warehouse_ID: self.edit_warehouse(wid)
        )

        delete_btn.clicked.connect(
            lambda checked=False, wid=warehouse_ID: self.delete_warehouse(wid)
        )

        action_layout.addWidget(edit_btn)
        action_layout.addWidget(delete_btn)

        index = self.table_model.index(row, 5)
        self.warehouse_table.setIndexWidget(index, action_widget)

    def to_open_add_warehouse(self):
        # TODO: Replace with db query later
        # handles create/insert

        data = self.show_add_warehouse_dialog(title="Add Warehouse")

        if data is None:
            return
        
        # db interaction
        print(data)
        result = self.services.admin_panel.add_warehouse(CreateWarehouse(
            address=data["address"],
            contact=data["contact"], # TODO: Missing Contacts Field,
            capacity=int(data["capacity"]),
            status=data["status"]
            ).model_dump())

        print(result)

        self.load_warehouse_data()

    def edit_warehouse(self, warehouse_ID):
        # TODO: replace with db commands to update later
        # handles updating

        warehouse = self.find_warehouse(warehouse_ID)

        if warehouse is None:
            QMessageBox.warning(self, "Warning", "Warehouse not found. Try again.")
            return

        edit_data = self.show_add_warehouse_dialog(
            title="Edit Warehouse",
            existing_data=warehouse
        )
        print(edit_data)
        if edit_data is None:
            return

        edit_data["id"] = warehouse_ID
        self.services.admin_panel.edit_warehouse(edit_data)
        
        self.load_warehouse_data()

    def delete_warehouse(self, warehouse_ID):
        # TODO: replace with db query later
        # handles deleting

        delete_confirm = QMessageBox.question(
            self,
            "Warehouse Deletion",
            "Are you sure you want to delete this warehouse?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if delete_confirm != QMessageBox.StandardButton.Yes:
            return

        self.services.admin_panel.delete_warehouse({"id":warehouse_ID})

        QMessageBox.information(self, "Deletion Successful", "Warehouse Deleted")

        self.load_warehouse_data()

    def find_warehouse(self, warehouse_ID):
        # TODO: replace with db query later
        # handles searching/selecting specific warehouse

        for warehouse in self.warehouses:
            if warehouse["id"] == warehouse_ID:
                return warehouse

        return None

    def show_add_warehouse_dialog(self, title, existing_data=None):
        loader = QUiLoader()

        dialog_ui = QFile("frontend/pages/inventory_management/ui/warehousedialog_fin.ui")

        if not dialog_ui.open(QFile.ReadOnly):
            QMessageBox.warning(self, "Error", "Could not open warehousedialog_fin.ui")
            return None

        add_dialog = loader.load(dialog_ui, self)

        
        dialog_ui.close()

        if add_dialog is None:
            QMessageBox.warning(self, "Error", "Could not load warehouse dialog.")
            return None

        if not isinstance(add_dialog, QDialog):
            QMessageBox.warning(
                self,
                "Error",
                "warehousedialog_fin.ui must be a QDialog. In Qt Designer, use 'Dialog without Buttons'."
            )
            return None

        add_dialog.setWindowFlags(
            add_dialog.windowFlags() | Qt.FramelessWindowHint
        )
        add_dialog.setAttribute(Qt.WA_TranslucentBackground)

        title_lbl = add_dialog.findChild(QLabel, "title_2")

        input_name = add_dialog.findChild(QLineEdit, "nameenter")
        input_status = add_dialog.findChild(QComboBox, "status_combobox")
        input_capacity = add_dialog.findChild(QLineEdit, "entercapacity")
        input_contact = add_dialog.findChild(QLineEdit, "contactenter")

        save_btn = add_dialog.findChild(QPushButton, "save_btn")
        cancel_btn = add_dialog.findChild(QPushButton, "cancel_btn")

        missing_widgets = []

        if input_name is None:
            missing_widgets.append("nameenter")
        if input_contact is None:
            missing_widgets.append("contactenter")
        if input_status is None:
            missing_widgets.append("status_combobox")
        if input_capacity is None:
            missing_widgets.append("entercapacity")
        if save_btn is None:
            missing_widgets.append("save_btn")
        if cancel_btn is None:
            missing_widgets.append("cancel_btn")

        if missing_widgets:
            QMessageBox.warning(
                self,
                "Dialog Error",
                "These objectNames were not found in Qt Designer:\n"
                + "\n".join(missing_widgets)
            )
            return None

        if title_lbl is not None:
            title_lbl.setText(title)

        if existing_data:
            input_name.setText(existing_data["address"])
            input_contact.setText(existing_data["contact"])
            input_status.setCurrentText(existing_data["status"])
            input_capacity.setText(
                str(existing_data["capacity"]).replace(",", "")
            )

        result_data = {}

        def save_data():
            name = input_name.text().strip()
            contact = input_contact.text().strip()
            status = input_status.currentText()
            capacity = input_capacity.text().strip().replace(",", "")

            if name == "":
                QMessageBox.warning(
                    add_dialog,
                    "Warehouse Address Missing",
                    "Enter warehouse address."
                )
                return
            
            if contact == "":
                QMessageBox.warning(
                    add_dialog,
                    "Warehouse Contact Missing",
                    "Enter warehouse contact."
                )
                return

            if capacity == "":
                QMessageBox.warning(
                    add_dialog,
                    "Capacity Value Missing",
                    "Enter a capacity value."
                )
                return

            if not capacity.isdigit():
                QMessageBox.warning(
                    add_dialog,
                    "Invalid Value",
                    "Enter a numeric value for capacity."
                )
                return

            result_data["address"] = name
            result_data["contact"] = contact
            result_data["status"] = status
            result_data["capacity"] = int(capacity)

            add_dialog.accept()

        save_btn.clicked.connect(save_data)
        cancel_btn.clicked.connect(add_dialog.reject)

        if add_dialog.exec() == QDialog.Accepted:
            return result_data

        return None