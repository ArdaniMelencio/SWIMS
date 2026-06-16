from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QListView, QComboBox, QHeaderView, QTableView, QSizePolicy, QFrame, QHBoxLayout, QLineEdit
from PySide6.QtCore import Qt
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader 
from PySide6.QtGui import QFont, QPixmap
        

class ProductInventoryPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)
    
        font = QFont("Inter", 17)
        font.setPointSize(15)
        font.setBold(True)


        self.dropdown_menu()

        search_bar = self.load_searchbar()
        layout.addWidget(search_bar)

        table_inventory = self.inventory_table()
        layout.addWidget(table_inventory,1)

        

      

        #Load dropdown menu
    def dropdown_menu(self):

        loader = QUiLoader()
        ui_combobox_file = QFile ("frontend/pages/inventory_management/ui/prodinv_combobox.ui") #get ui file
        ui_combobox_file.open(QFile.ReadOnly) #to open the file in readonly state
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

        combobox = self.ui_combobox.findChild(QComboBox, "combobox_prodinv")
        control_layout.addWidget(combobox)
        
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
            search_icon.setPixmap(pixmap.scaled(16, 16, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        search_icon.setStyleSheet("border: none; background: transparent;")
        
        search_input = QLineEdit()
        search_input.setPlaceholderText("Search ID, SKU, etc....")
        search_input.setStyleSheet("background-color: transparent; border: none; color: #ffffff; font-size: 14px; padding: 10px 0px;")
      
        search_inner_layout.addWidget(search_icon)
        search_inner_layout.addWidget(search_input)
        control_layout.addWidget(search_container, 1)
        
        return control_frame

    def inventory_table (self):

        #load table view
        loader = QUiLoader()

        prodinv_tableview_file = QFile("frontend/pages/inventory_management/ui/prod_inv_tableview.ui")
        prodinv_tableview_file.open(QFile.ReadOnly)
        self.prodinv_tableview =loader.load(prodinv_tableview_file, self)

        self.prodinv_tableview.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )


        self.prodinv_table = self.prodinv_tableview.findChild(QTableView, "prod_inv_view")
        prodinv_tableview_file.close()

        self.prodinv_table.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        header = self.prodinv_table.horizontalHeader()

        header.setSectionResizeMode(QHeaderView.Stretch)

        self.prodinv_table.setStyleSheet("""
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
            """)

        return self.prodinv_tableview
    
        


