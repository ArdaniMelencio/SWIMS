import sys
from types import NoneType
from typing import Dict, Optional
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableView, QHeaderView, QAbstractItemView, QDialog, QComboBox, 
    QMessageBox, QGraphicsDropShadowEffect, QListView, QApplication,
    QFrame
)
from PySide6.QtCore import Qt, QSortFilterProxyModel, Signal, QSize
from PySide6.QtGui import QPixmap, QStandardItemModel, QStandardItem, QColor, QIcon, QCursor

from frontend.services.service_container import ServiceContainer
from shared.schemas.product_schema import CreateProduct, UpdateProduct

PRODUCT_TYPE_CHOICES = ["Skincare", "Haircare"]


class ProductProxyModel(QSortFilterProxyModel):
    """
    Custom proxy model bypassing complex filters to pass table data directly.
    """
    def __init__(self):
        super().__init__()

    def filterAcceptsRow(self, source_row, source_parent):
        return True


class AddProductDialog(QDialog):
    """
    Modal interface window managing product profile insertions and attributes cataloging.
    """
    def __init__(self, parent : None = None, initial_data : Optional[Dict] = None):
        super().__init__(parent)
        self.initial_data = initial_data
        self.setup_window_properties()
        self.setup_ui()
        self.setStyleSheet(self.get_product_dialog_qss())

        if self.initial_data:
            self.prepopulate_fields()

    def setup_window_properties(self):
        self.setWindowTitle("Product Profile")
        self.setObjectName("Dialog")
        self.setModal(True)
        height = 500 if self.initial_data else 580 
        self.setFixedSize(550, height)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def get_product_dialog_qss(self):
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

        title_text = "Edit Product Details" if self.initial_data else "Add New Product"

        header_bar = QLabel(title_text)
        header_bar.setObjectName("title_2")
        header_bar.setAlignment(Qt.AlignCenter)

        header_layout.addWidget(header_bar)

        body = QFrame()
        body.setObjectName("body")

        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(25, 20, 25, 25)
        body_layout.setSpacing(15)

        body_layout.addLayout(self.build_form_layout())
        body_layout.addLayout(self.build_button_layout())

        card_layout.addWidget(header_frame)
        card_layout.addWidget(body)

        dialog_layout.addWidget(card)

    def build_form_layout(self):
        form_layout = QVBoxLayout()
        form_layout.setContentsMargins(0, 0, 0, 0)
        form_layout.setSpacing(15)

        #una na sha
        if not self.initial_data:
            sku_label = QLabel("SKU")
            self.sku_input = QLineEdit()
            self.sku_input.setPlaceholderText("Enter unique tracking SKU code")

            form_layout.addWidget(sku_label)
            form_layout.addWidget(self.sku_input)

        #pangalawa na sha
        name_label = QLabel("Product Name")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter official product name")

        form_layout.addWidget(name_label)
        form_layout.addWidget(self.name_input)

        #3rd
        type_label = QLabel("Product Type / Category")
        self.type_dropdown = QComboBox()
        self.type_dropdown.setView(QListView())
        self.type_dropdown.addItems(["Choose Product Category"] + PRODUCT_TYPE_CHOICES)

        form_layout.addWidget(type_label)
        form_layout.addWidget(self.type_dropdown)

        #4th
        price_label = QLabel("Price")
        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Enter price of product")

        form_layout.addWidget(price_label)
        form_layout.addWidget(self.price_input)

        return form_layout

    def build_button_layout(self):
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(0, 10, 0, 0)
        btn_layout.setSpacing(6)

        action_text = "SAVE CHANGES" if self.initial_data else "SAVE"

        save_btn = QPushButton(action_text)
        save_btn.setObjectName("save_btn")
        save_btn.setCursor(Qt.PointingHandCursor)
        save_btn.clicked.connect(self.validate_and_accept)

        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setObjectName("cancel_btn")
        cancel_btn.setCursor(Qt.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)

        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(cancel_btn)

        return btn_layout

    def prepopulate_fields(self):
        self.name_input.setText(self.initial_data["name"])
        self.type_dropdown.setCurrentText(self.initial_data["type"])
        self.price_input.setText(self.initial_data["price"])

    def validate_and_accept(self):
        if not self.name_input.text().strip() or self.type_dropdown.currentText() == "Choose Product Category":
            QMessageBox.warning(self, "Invalid Entry Data", "All fields must be answered before saving.")
            return
            
        if not self.initial_data and self.sku_input.text().strip() == "":
            QMessageBox.warning(self, "Invalid Entry Data", "A unique inventory track SKU code must be defined.")
            return
            
        self.accept()

    def get_form_data(self):
        data = {
            "name": self.name_input.text().strip(),
            "type": self.type_dropdown.currentText(),
            "price":self.price_input.text().strip()
        }
        if not self.initial_data:
            data["sku"] = self.sku_input.text().strip()
            data["price"] = self.price_input.text().strip()
        else:
            data["sku"] = self.initial_data["sku"]
            data["price"] = self.price_input.text().strip()
        return data


class ProductsPage(QWidget):
    """
    Administrative warehouse panel module showing product lines maps and specifications.
    """
    page_requested = Signal(str)

    def __init__(self, services : ServiceContainer):
        super().__init__()
        self.services : ServiceContainer = services
        
        self.setup_layouts()
        self.setup_table()
        self.load_debug_rows()
        self.load_product_data()
    
    def setup_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(20)

        # Top Control Navigation bar row block
        top_navigation_bar = QHBoxLayout()
        
        self.back_btn = QPushButton("← Back")
        self.back_btn.setCursor(Qt.PointingHandCursor)
        self.back_btn.setStyleSheet("""
            QPushButton {
                background-color: #1e1e1e; color: #E3E3E3; border: 1px solid #2a2a2a;
                padding: 8px 16px; border-radius: 6px; font-size: 14px; font-weight: bold;
            }
            QPushButton:hover { background-color: #242424; border-color: #fda528; }
        """)
        self.back_btn.clicked.connect(lambda: self.page_requested.emit("admin"))
        top_navigation_bar.addWidget(self.back_btn, alignment=Qt.AlignLeft)
        
        add_product_btn = QPushButton("+ Add Product")
        add_product_btn.setCursor(Qt.PointingHandCursor)
        add_product_btn.setStyleSheet("""
            QPushButton {
                background-color: #fda528; color: #121212; border: none;
                padding: 8px 16px; border-radius: 6px; font-size: 12px; font-weight: bold;
            }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        add_product_btn.clicked.connect(self.handle_add_product_popup)
        top_navigation_bar.addWidget(add_product_btn, alignment=Qt.AlignRight)
        
        self.main_layout.addLayout(top_navigation_bar)

    def setup_table(self):
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(["SKU", "Product Name", "Type", "Price", "Actions"])

        self.proxy_model = ProductProxyModel()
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
        
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.Interactive)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)

        self.table.setColumnWidth(2, 140)
        self.table.setColumnWidth(3, 120)

        for col_idx, min_w in enumerate([200, 220, 130, 110]):
            header.setMinimumSectionSize(min_w)

        self.main_layout.addWidget(self.table)

    def load_debug_rows(self):
        pass

    def load_product_data(self):
        """Standardized reader pipeline mimicking warehouse data refresh mechanics."""
        self.table_model.removeRows(0, self.table_model.rowCount())
        products = self.services.admin_panel.get_all_products()
        
        if isinstance(products, NoneType):
            return
            
        for product in products:
            self.append_table_rows(
                name=product["name"],
                sku=product["sku"],
                p_type=product.get("product_type"),
                price=product["price"]
            )

    def append_table_rows(self, name, sku, p_type, price):
        """Appends rows symmetrically and attaches inline action layouts per item row."""
        row_items = [
            QStandardItem(sku), 
            QStandardItem(name),
            QStandardItem(p_type),
            QStandardItem(f"{float(price):.2f}"),
            QStandardItem("")
        ]
        
        self.table_model.appendRow(row_items)
        current_row = self.table_model.rowCount() - 1
        
        self.button_actions(current_row, sku)

    def button_actions(self, row, sku_code):
        """Assembles interactive widget controls within actions column boundary cells."""
        action_widget = QWidget()
        action_layout = QHBoxLayout(action_widget)
        action_layout.setContentsMargins(10, 0, 10, 0)
        action_layout.setSpacing(15)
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

        edit_btn.setToolTip("Edit Product")
        delete_btn.setToolTip("Delete Product")
        edit_btn.setCursor(QCursor(Qt.PointingHandCursor))
        delete_btn.setCursor(QCursor(Qt.PointingHandCursor))
        edit_btn.setIconSize(QSize(16, 16))
        delete_btn.setIconSize(QSize(16, 16))

        icon_button_style = """
            QPushButton { background-color: transparent; border: none; }
            QPushButton:hover { background-color: #2A2A2A; border-radius: 6px; }
            QPushButton:pressed { background-color: #333333; border-radius: 6px; }
            """
        edit_btn.setStyleSheet(icon_button_style)
        delete_btn.setStyleSheet(icon_button_style)

        # Uses the clear unique SKU code binding paradigm to bypass table index shifts safely
        edit_btn.clicked.connect(lambda checked=False, s=sku_code: self.handle_edit_row(s))
        delete_btn.clicked.connect(lambda checked=False, s=sku_code: self.handle_delete_row(s))

        action_layout.addWidget(edit_btn)
        action_layout.addWidget(delete_btn)

        # Map directly to column index 4 (Actions)
        source_index = self.table_model.index(row, 4)
        proxy_index = self.proxy_model.mapFromSource(source_index)
        self.table.setIndexWidget(proxy_index, action_widget)

    def handle_add_product_popup(self):
        dialog = AddProductDialog(self)
        if self.window():
            main_geo = self.window().geometry()
            dialog.move(main_geo.center().x() - (dialog.width() // 2), main_geo.center().y() - (dialog.height() // 2))

        if dialog.exec() == QDialog.Accepted:
            data = dialog.get_form_data()
            
            self.services.admin_panel.add_product(CreateProduct(
                id=data["sku"],
                name=data["name"],
                description="",
                product_type=data["type"],
                price=data["price"]      
            ).model_dump())

            self.load_product_data()

    def handle_edit_row(self, sku_code):
        target_row = -1
        for row in range(self.table_model.rowCount()):
            if self.table_model.item(row, 0).text() == sku_code:
                target_row = row
                break

        if target_row == -1:
            return

        current_data = { #binago ko(pinagbaliktad 1 at 0)
            "sku": self.table_model.item(target_row, 0).text(),
	        "name": self.table_model.item(target_row, 1).text(),
            "type": self.table_model.item(target_row, 2).text(),
            "price": self.table_model.item(target_row, 3).text()
        }

        dialog = AddProductDialog(self, initial_data=current_data)
        if dialog.exec() == QDialog.Accepted:
            updated = dialog.get_form_data()
                        
            self.services.admin_panel.edit_product(
                UpdateProduct(
                    id=sku_code,
                    name=updated["name"],
                    product_type=updated["type"],
                    price=float(updated["price"])
                ).model_dump())
            
            self.load_product_data()

    def handle_delete_row(self, sku_code):
        confirm = QMessageBox(self)
        confirm.setIcon(QMessageBox.Question)
        confirm.setWindowTitle("Confirm Removal")
        confirm.setText(f"Are you sure you want to delete Product SKU: {sku_code}?")
        confirm.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm.setStyleSheet("""
            QMessageBox { background-color: #1a1a1a; } QLabel { color: #ffffff; font-size: 14px; }
            QPushButton { background-color: #e67e22; color: #ffffff; padding: 5px 15px; border-radius: 4px; min-width: 65px; }
            QPushButton:hover { background-color: #f39c12; }
        """)
        
        if confirm.exec() == QMessageBox.Yes:
<<<<<<< HEAD
=======
            # #TODO requests.delete(f"http://127.0.0.1:8000/system/products/delete/{sku_code}")
            print(sku_code)
>>>>>>> 856172fcd250750fe898e87cd11c2ce4337bbbb8
            self.services.admin_panel.delete_product({"id": sku_code})
            self.load_product_data()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("QWidget { background-color: #121212; }")
    window = ProductsPage()
    window.show()
    sys.exit(app.exec())