from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt

class StockMovementPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("Stock Movement Page")
        label.setAlignment(Qt.AlignCenter)

        layout.addWidget(label)
