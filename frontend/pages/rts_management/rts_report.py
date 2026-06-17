from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

class RTSReportPage(QWidget):
    def __init__(self, services):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        loader = QUiLoader()

        report_file = QFile("frontend/pages/rts_management/ui/rtsreportpage.ui")
        report_file.open(QFile.ReadOnly)
        self.report_dashboard = loader.load(report_file, self)
        report_file.close()

        self.report_dashboard.layout().setSpacing(5)
        self.report_dashboard.layout().setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.report_dashboard, 1)
