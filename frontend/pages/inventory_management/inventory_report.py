from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHeaderView, QTableView, QSizePolicy, QScrollArea, QListView, QComboBox
from PySide6.QtCore import Qt
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QStandardItemModel, QStandardItem, QFont, QPixmap

class InventoryReportPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)
        layout.setAlignment(Qt.AlignHCenter)
        

    

        #cards

        loader = QUiLoader()

        report_dashboard_file = QFile("frontend/pages/inventory_management/ui/report_cards.ui")
        report_dashboard_file.open(QFile.ReadOnly)
        self.report_dashboard = loader.load(report_dashboard_file)
        report_dashboard_file.close()

        self.report_dashboard.setSizePolicy(
        QSizePolicy.Expanding,
        QSizePolicy.Expanding
        )

        
        self.combobox = self.report_dashboard.findChild(QComboBox, "report_export")

        self.scrollarea = self.report_dashboard.findChild(QScrollArea, "scrollArea")
        self.scrollarea.setWidgetResizable(True)
        

        self.report_dashboard.report_export.setView(QListView())
        self.report_dashboard.report_export.setStyleSheet("""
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
        
        

        layout.addWidget(self.report_dashboard)
