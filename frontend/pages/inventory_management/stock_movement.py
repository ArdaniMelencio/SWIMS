from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHeaderView, QTableView, QSizePolicy, QHBoxLayout, QLineEdit, QFrame
from PySide6.QtCore import Qt, QSortFilterProxyModel
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QStandardItemModel, QStandardItem, QFont, QPixmap


class StockMovementPage(QWidget):
    def __init__(self, services):
        super().__init__()

        layout_top = QVBoxLayout(self)
        layout_top.setContentsMargins(30, 20, 30, 20)
        layout_top.setSpacing(20)

        layout_top.addWidget(self.search_bar())
        layout_top.addWidget(self.stock_movement_table(),1)
    
    def get_stock_movements (self):
        #TODO: Insert from DB

        # return [] // to return values from db

        #use fake data to mimic for now

        return [
            (
           "Anti-Aging Tallow Cream",
            "tallowcream",
            "Stock Out",
            "500",
            "00001",
            "05-29-26 6:45PM"
            ),
            (
            "Anti-Aging Facial Wash",
            "tallowcleanser",
            "Stock In",
            "10000",
            "00002",
            "05-30-26 11:33AM"
            )
        ]
    

    
    def search_bar (self):
        #Search Bar

        control_frame = QFrame()
        control_layout = QHBoxLayout(control_frame)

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
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search ID, SKU, etc....")
        self.search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
        
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.search_input)
        control_layout.addWidget(search_container, stretch=4)

        return control_frame
        

    def stock_movement_table(self):
        #Loading Table UI#

        loader = QUiLoader()
        table_file = QFile ("frontend/pages/inventory_management/ui/stock_movement.ui")
        table_file.open(QFile.ReadOnly)

        self.ui = loader.load(table_file, self)

        self.table_frame = self.ui.findChild(QFrame, "table_frame")
        self.table = self.ui.findChild(QTableView, "stock_movement_view")

        self.table_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.ui.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.setShowGrid(True)
        self.table.horizontalHeader().setVisible(True)
        self.table.verticalHeader().setVisible(False)

        if self.ui.layout() is None:
            ui_layout = QVBoxLayout(self.ui)
            ui_layout.setContentsMargins(0, 0, 0, 0)
            ui_layout.setSpacing(0)
            ui_layout.addWidget(self.table_frame)

        if self.table_frame.layout() is None:
            frame_layout = QVBoxLayout(self.table_frame)
            frame_layout.setContentsMargins(0, 0, 0, 0)
            frame_layout.setSpacing(0)
            frame_layout.addWidget(self.table)
        

        stock_movement_model = QStandardItemModel()

        #Headers
        stock_movement_model.setHorizontalHeaderLabels([
        "Product Name",
        "SKU",
        "Type",
        "Quantity",
        "Employee ID",
        "Date & Time"
        ])

        #for loop to fetch row data (dummmy) using def get_stock_movements
        for row in self.get_stock_movements():
            stock_movement_model.appendRow([
                QStandardItem(str(value))
                for value in row
            ])

        self.table.setModel(stock_movement_model)
        
        table_file.close()

        self.proxy_model = QSortFilterProxyModel()
        self.proxy_model.setSourceModel(stock_movement_model)
        self.proxy_model.setFilterCaseSensitivity(Qt.CaseInsensitive)
        self.proxy_model.setFilterKeyColumn(-1) #to search all possible columns
        
        self.table.setModel(self.proxy_model)

        self.search_input.textChanged.connect(
            self.proxy_model.setFilterFixedString
        )

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)


        return self.ui
    
        
        

        

        
      

