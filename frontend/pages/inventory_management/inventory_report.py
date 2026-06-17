from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHeaderView, QTableView, QSizePolicy, QScrollArea, QListView, QComboBox
from PySide6.QtCore import Qt
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QStandardItemModel, QStandardItem, QFont, QPixmap

class InventoryReportPage(QWidget):
    def __init__(self, services):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.report_cards())

        #cards
    def report_cards (self):

        loader = QUiLoader()

        report_dashboard_file = QFile("frontend/pages/inventory_management/ui/reportpage.ui")
        report_dashboard_file.open(QFile.ReadOnly)
        self.report_dashboard = loader.load(report_dashboard_file, self)

        report_dashboard_file.close()

        self.report_dashboard.layout().setSpacing(5)
        self.report_dashboard.layout().setContentsMargins(0, 0, 0, 0)

        return self.report_dashboard