import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QPushButton, QLabel
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from frontend.style import SIDEBAR_STYLE

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SWIMS - Zenith™")
        self.resize(1280, 720)
        self.setWindowIcon(QIcon("frontend/assets/TEMP_ICON.ico"))

        central = QWidget()
        self.setCentralWidget(central)

        # MAIN LAYOUT (horizontal split)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # -------------------
        # - - SIDE NAVBAR - -
        # -------------------
        sidebar = QVBoxLayout()
        sidebar.setContentsMargins(10, 20, 10, 20)
        sidebar.setSpacing(10)

        btn_dashboard = QPushButton("Dashboard")
        btn_add_product = QPushButton("Add Product")
        btn_inventory = QPushButton("Inventory")
        btn_orders = QPushButton("Orders")

        sidebar.addWidget(btn_dashboard)
        sidebar.addWidget(btn_add_product)
        sidebar.addWidget(btn_inventory)
        sidebar.addWidget(btn_orders)
        sidebar.addStretch()

        sidebar_widget = QWidget()
        sidebar_widget.setLayout(sidebar)
        sidebar_widget.setFixedWidth(200)

        # -------------------
        # - - - CONTENT - - -
        # -------------------
        self.content = QLabel("Welcome to Dashboard")
        self.content.setAlignment(Qt.AlignCenter)

        # add_widgets
        main_layout.addWidget(sidebar_widget)
        main_layout.addWidget(self.content)

        # style
        self.setStyleSheet(SIDEBAR_STYLE)

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())