from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout,
    QPushButton, QLabel
)

class AuditLogsPage(QWidget):

    page_requested = Signal(str)

    def __init__(self, services=None):
        super().__init__()

        self.services = services

        layout = QVBoxLayout(self)

        self.back_btn = QPushButton("← Back")
        self.title = QLabel("Audit Logs")

        layout.addWidget(self.back_btn)
        layout.addWidget(self.title)
        layout.addStretch()

        self.back_btn.clicked.connect(
            lambda: self.page_requested.emit("admin")
        )