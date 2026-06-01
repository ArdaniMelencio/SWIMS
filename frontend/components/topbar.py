from PySide6 import QtWidgets, QtCore
from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton

class Topbar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi()

    def setupUi(self):
        self.setObjectName("topbar")
        self.setFixedHeight(60) 

        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(20, 0, 20, 0) 
        self.layout.setSpacing(15)

        self.title_label = QLabel("Dashboard")
        self.title_label.setObjectName("topbar_title")
        self.layout.addWidget(self.title_label)

        self.layout.addStretch()

        self.profile_btn = QPushButton("Profile")
        self.profile_btn.setObjectName("topbar_profile_btn")
        self.profile_btn.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.layout.addWidget(self.profile_btn)

        self.settings_btn = QPushButton("Settings")
        self.settings_btn.setObjectName("topbar_settings_btn")
        self.settings_btn.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.layout.addWidget(self.settings_btn)

    def set_title(self, text: str):
        self.title_label.setText(text)