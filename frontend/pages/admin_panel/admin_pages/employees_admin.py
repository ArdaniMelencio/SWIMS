from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton

class EmployeesPage(QWidget):

    page_requested = Signal(str)

    def __init__(self, services=None):
        super().__init__()

        layout = QVBoxLayout(self)

        self.back_btn = QPushButton("← Back")

        layout.addWidget(self.back_btn)
        layout.addStretch()

        self.back_btn.clicked.connect(
            lambda: self.page_requested.emit("admin")
        )