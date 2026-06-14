from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHeaderView, QTableView, QSizePolicy, QHBoxLayout, QLineEdit, QFrame
from PySide6.QtCore import Qt
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QStandardItemModel, QStandardItem, QFont, QPixmap


class StockMovementPage(QWidget):
    def __init__(self):
        super().__init__()

        layout_top = QVBoxLayout(self)
        layout_top.setContentsMargins(20, 20, 20, 20)
        layout_top.setSpacing(20)
    
    

        #Search Bar
        control_layout = QHBoxLayout()

        control_layout.setSpacing(15)
        
        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                border: 1px solid #2a2a2a;
                border-left: 3px solid #FFD8A1;
                border-radius: 5px;
            }
        """)
        search_inner_layout = QHBoxLayout(search_container)
        search_inner_layout.setContentsMargins(10, 0, 10, 0)
        
        

        search_icon = QLabel()
        search_icon.setFixedSize(16, 16)
        pixmap = QPixmap("frontend/assets/search_icon.svg")
        if not pixmap.isNull():
            search_icon.setPixmap(pixmap.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        search_icon.setStyleSheet("border: none; background: transparent;")
        
        search_input = QLineEdit()
        search_input.setPlaceholderText("Search ID, SKU, etc....")
        search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(search_input)
        control_layout.addWidget(search_container, stretch=4)

        layout_top.addLayout(control_layout)
        

        #Loading Table UI#

        loader = QUiLoader()
        table_file = QFile ("frontend/pages/inventory_management/ui/stock_movement.ui")
        table_file.open(QFile.ReadOnly)
        self.ui = loader.load(table_file, self)
        layout_top.addWidget(self.ui, 10)
        self.table_frame = self.ui.findChild(QFrame, "table_frame")
        self.table = self.ui.findChild(QTableView, "stock_movement_view")
        self.table_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.ui.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.setShowGrid(True)
        self.table.horizontalHeader().setVisible(True)

        self.ui.layout().setContentsMargins(0, 0, 0, 0)
        self.ui.layout().setSpacing(0)

        self.table_frame.layout().setContentsMargins(0, 0, 0, 0)
        self.table_frame.layout().setSpacing(0)

        '''self.table.setStyleSheet("""
            QTableView {
                background-color: transparent;
                border: none;
                color: #E6E6E6;
                gridline-color: #373737;
            }

            QHeaderView::section {
                background-color: rgb(148, 128, 82);
                color: #F4F6FC;
                padding: 10px;
                border: 1px solid #373737;
            }
            """) '''

        stock_movement_model = QStandardItemModel()

        stock_movement_model.setHorizontalHeaderLabels([
        "Product Name",
        "SKU",
        "Type",
        "Quantity",
        "Employee ID",
        "Date & Time"
        ])


        stock_movement_model.appendRow ([
            QStandardItem("Anti-Aging Tallow Cream"),
            QStandardItem("tallowcream"),
            QStandardItem("Stock Out"),
            QStandardItem("500"),
            QStandardItem("00001"),
            QStandardItem("05-29-26 6:45PM")

        ])

        self.table.setModel(stock_movement_model)
        
        table_file.close()

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        

        

        
      

