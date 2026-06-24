from PySide6.QtWidgets import QPushButton, QWidget, QLabel, QVBoxLayout, QComboBox, QHeaderView, QTableView, QSizePolicy, QFrame, QHBoxLayout, QLineEdit
from PySide6.QtCore import Qt, QSortFilterProxyModel
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader 
from PySide6.QtGui import QFont, QPixmap, QStandardItemModel, QStandardItem

class ProductInventoryFilterProxy(QSortFilterProxyModel):
    def __init__ (self):
        super().__init__()
        self.text_search = ""
        self.stock_filter= "All Products"
        self.low_stock_limit = 500

    def search_text_set (self, text):
            self.text_search = text.lower() #to make searching case insensitive
            self.invalidateFilter()

    def dropdown_text_set (self, text):
            self.stock_filter = text
            self.invalidateFilter()

    def filterAcceptsRow (self, row_source, parent_source):
        model = self.sourceModel()

        product_column = 0
        sku_column = 1
        qty_column = 6

        product_index = model.index(row_source, product_column, parent_source)
        sku_index = model.index(row_source, sku_column, parent_source)
        qty_index = model.index(row_source, qty_column, parent_source)

        product_name = str(model.data(product_index)).lower()
        sku = str(model.data(sku_index)).lower()

        try:
             qty = int(model.data(qty_index))
        except (TypeError, ValueError):
             qty = 0


         #search bar filter
        if self.text_search:
            
            found = False
            for column in range (model.columnCount()):
                row_index = model.index(row_source, column, parent_source)
                row_value = str(model.data(row_index)).lower()

                if self.text_search in row_value:
                    found = True
                    break
                  
            if not found:
                 return False
    
        #stock filter dropdown

        if self.stock_filter == "All Products":
             return True
        
        elif self.stock_filter == "In Stock":
             return qty > self.low_stock_limit
        
        elif self.stock_filter == "Low Stock":
             return 0 < qty <= self.low_stock_limit
        
        elif self.stock_filter == "Out of Stock":
             return qty == 0
        
        return True


class ProductInventoryPage(QWidget):
    def __init__(self, services):
        super().__init__()

        self.services = services

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)
    
        font = QFont("Inter", 17)
        font.setPointSize(15)
        font.setBold(True)


        self.dropdown_menu()

        search_bar = self.load_searchbar()
        layout.addWidget(search_bar)

        refresh_btn = QPushButton("↻ Refresh")
        refresh_btn.setCursor(Qt.PointingHandCursor) # pyright: ignore[reportAttributeAccessIssue]
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #fda528; color: #121212; border: none;
                padding: 8px 16px; border-radius: 6px; font-size: 14px; font-weight: bold;
            }
            QPushButton:hover { background-color: #FFB64F; }
        """)
        refresh_btn.clicked.connect(self.get_product_inventory)

        layout.addWidget(refresh_btn, alignment=Qt.AlignRight)        

        table_inventory = self.inventory_table()
        layout.addWidget(table_inventory,1)
      
    def get_product_inventory(self):
        
        products = self.services.inventory_management.product_inventory()
        
        self.product_inventory_model.removeRows(0, self.product_inventory_model.rowCount())

        
        #          QStandardItem(str(row.get(value)))
         #         for value in row]


        for row in products:
            inproc = (row.get("stock_in") or 0) - (row.get("stock_pull") or 0)
            stockcount = (row.get("stock_pull") or 0) - (row.get("stock_out") or 0)
            self.product_inventory_model.appendRow([
                  QStandardItem(str(row.get("product_name"))),
                  QStandardItem(str(row.get("inventory_id"))),
                  QStandardItem(str(row.get("stock_in"))),
                  QStandardItem(str(row.get("stock_pull"))),
                  QStandardItem(str(row.get("stock_out"))),
                  QStandardItem(str(inproc)),
                  QStandardItem(str(stockcount)),
            ])    

        #Load dropdown menu
    def dropdown_menu(self):

        loader = QUiLoader()
        ui_combobox_file = QFile ("frontend/pages/inventory_management/ui/prodinv_combobox.ui") #get ui file
        ui_combobox_file.open(QFile.ReadOnly) # pyright: ignore[reportAttributeAccessIssue] #to open the file in readonly state
        self.ui_combobox = loader.load(ui_combobox_file, self) #to load the file
        ui_combobox_file.close()

        return self.ui_combobox
        
        
         # 2. CONTROL BAR
    def load_searchbar(self):
        control_frame = QFrame()
        control_frame.setFixedHeight(55)

        control_frame.setStyleSheet ("""
            QFrame{
            background-color:transparent;
            border: none;
                     }""")
        
        control_layout = QHBoxLayout(control_frame)
        control_layout.setSpacing(15)

        self.combobox = self.ui_combobox.findChild(QComboBox, "combobox_prodinv")
        if self.combobox != None:
            control_layout.addWidget(self.combobox)
        
        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;;
                border: 1px solid #2a2a2a;
                border-left: 3px solid #FFD8A1;
                border-radius: 5px;
            }
        """)
        #search container 
        
        search_inner_layout = QHBoxLayout(search_container)
        search_inner_layout.setContentsMargins(10, 0, 10, 0)
        search_inner_layout.setSpacing(10)
       

        search_icon = QLabel()
        search_icon.setFixedSize(16, 16)
        pixmap = QPixmap("frontend/assets/search_icon.svg")
        if not pixmap.isNull():
            search_icon.setPixmap(pixmap.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation)) # pyright: ignore[reportAttributeAccessIssue]
        search_icon.setStyleSheet("border: none; background: transparent;")
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search Product Name, SKU, etc....")
        self.search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
      
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(self.search_input)
        control_layout.addWidget(search_container, 1)
        
        return control_frame

    def inventory_table (self):

        #load table view
        loader = QUiLoader()

        prodinv_tableview_file = QFile("frontend/pages/inventory_management/ui/prod_inv_tableview.ui")
        prodinv_tableview_file.open(QFile.ReadOnly) # pyright: ignore[reportAttributeAccessIssue]

        self.prodinv_tableview =loader.load(prodinv_tableview_file, self)
        self.table_frame = self.prodinv_tableview.findChild(QFrame, "table_frame")
        if self.table_frame is not None:
            self.table_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding) # type: ignore
        self.prodinv_tableview.setSizePolicy(
            QSizePolicy.Expanding, # pyright: ignore[reportAttributeAccessIssue]
            QSizePolicy.Expanding # pyright: ignore[reportAttributeAccessIssue]
        )

        self.prodinv_table = self.prodinv_tableview.findChild(QTableView, "inv_table")
        prodinv_tableview_file.close()

        if self.prodinv_table is not None: 
            self.prodinv_table.setSizePolicy(
                QSizePolicy.Expanding, # pyright: ignore[reportAttributeAccessIssue]
                QSizePolicy.Expanding # pyright: ignore[reportAttributeAccessIssue]
            )

            self.prodinv_table.verticalHeader().setDefaultSectionSize(48)
            self.prodinv_table.horizontalHeader().setVisible(True)
            self.prodinv_table.verticalHeader().setVisible(False)

        if self.prodinv_tableview.layout() is None:
            ui_layout = QVBoxLayout(self.prodinv_tableview)
            ui_layout.setContentsMargins(0, 0, 0, 0)
            ui_layout.setSpacing(0)
            ui_layout.addWidget(self.table_frame)

        if self.table_frame.layout() is None:
            frame_layout = QVBoxLayout(self.table_frame)
            frame_layout.setContentsMargins(0, 0, 0, 0)
            frame_layout.setSpacing(0)
            frame_layout.addWidget(self.prodinv_table)



        header = self.prodinv_table.horizontalHeader()

        header.setSectionResizeMode(QHeaderView.Stretch)

        
        #create table model
        product_inventory_model = QStandardItemModel()

        #Headers
        product_inventory_model.setHorizontalHeaderLabels([
            "Product",
            "SKU",
            "Stock In",
            "Stock Pull",
            "Stock Out",
            "In-Process",
            "Stock Count"
        ])

        #for loop to fetch row data (dummmy) using def get_product_inventory
    
        self.product_inventory_model = product_inventory_model

        self.get_product_inventory()  

        self.proxy_model = ProductInventoryFilterProxy()
        self.proxy_model.setSourceModel(product_inventory_model)

        self.prodinv_table.setModel(self.proxy_model)

        self.search_input.textChanged.connect(
        self.proxy_model.search_text_set
            )

        self.combobox.currentTextChanged.connect(
        self.proxy_model.dropdown_text_set
            )

        
        return self.prodinv_tableview
    
        


