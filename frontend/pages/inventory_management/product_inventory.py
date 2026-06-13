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

      

        #Load dropdown menu
        loader = QUiLoader()
        ui_combobox_file = QFile ("frontend/pages/inventory_management/ui/prodinv_combobox.ui")
        ui_combobox_file.open(QFile.ReadOnly)
        self.ui_combobox = loader.load(ui_combobox_file, self)
        ui_combobox_file.close()
        

        
        self.ui_combobox.combobox_prodinv.setView(QListView())
        self.ui_combobox.combobox_prodinv.setStyleSheet("""
            QComboBox{
            background-color: rgb(34, 34, 34);
            color: rgb(230, 230, 230); 
            border: 1px solid rgb(244, 246, 252);
            font-size: 12pt;
            padding-left: 5px;
                                                        }


            QComboBox:hover {
                background-color: rgb(45, 45, 45);
            }

            QComboBox:selected {
                background-color: rgb(55, 55, 55);
                color: white;
            }

            QComboBox QAbstractItemView {
            background-color:rgb(40, 40, 40);
            color:rgb(244, 246, 252);
            selection-background-color: rgb(55, 55, 55);
            selection-color: white;
            border: 1px solid rgb(244, 246, 252);
            padding: 4px;
            outline: 0;
            font-size: 10pt;
            }

            QComboBox::drop-down {
            border: none;
            }

            QComboBox::down-arrow {
            image: url(frontend/assets/dropdown.svg);
            width: 15px;
            height: 15px;
            padding-right: 10px

            }
                       """)
        
         # 2. CONTROL BAR

        control_frame = QFrame()

        control_frame.setStyleSheet ("""
            QFrame{
            background-color: #1e1e1e;
            border: 1px solid #2a2a2a;
                     }""")
        
        control_layout = QHBoxLayout(control_frame)
        control_layout.setSpacing(15)

        combobox = self.ui_combobox.findChild(QComboBox, "combobox_prodinv")
        control_layout.addWidget(combobox)
        
        search_container = QWidget()
        search_container.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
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
        control_layout.addWidget(search_container)
        
        layout.addLayout(control_layout)
        layout.addWidget(control_frame)

        #load table view
        loader = QUiLoader()

        prodinv_tableview_file = QFile("frontend/pages/inventory_management/ui/prod_inv_tableview.ui")
        prodinv_tableview_file.open(QFile.ReadOnly)
        self.prodinv_tableview =loader.load(prodinv_tableview_file, self)

        self.prodinv_table = self.prodinv_tableview.findChild(QTableView, "prod_inv_view")
        prodinv_tableview_file.close()

        self.prodinv_table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.prodinv_tableview.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout.addWidget(self.prodinv_tableview, 6)


