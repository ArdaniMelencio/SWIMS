from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton, QMenu
from PySide6.QtGui import QIcon

class Topbar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi()

    def setupUi(self):
        self.setObjectName("topbar")
        self.setFixedHeight(60) 
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(20, 0, 20, 0) 
        self.layout.setSpacing(15)

        self.title_label = QLabel("INVENTORY")
        self.title_label.setObjectName("topbar_title")
        self.layout.addWidget(self.title_label)

        self.layout.addStretch()

        self.profile_btn = QPushButton()
        self.profile_btn.setObjectName("profile_btn")
        self.profile_btn.setIcon(QIcon("frontend/assets/profile.svg"))
        self.profile_btn.setFixedSize(40, 40)
        self.profile_btn.setIconSize(QSize(30, 30))
        self.profile_btn.clicked.connect(self.show_profile_menu)
        self.layout.addWidget(self.profile_btn)

        self.layout.addSpacing(10)

        self.settings_btn = QPushButton()
        self.settings_btn.setObjectName("topbar_settings_btn")
        self.settings_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.settings_btn.setIcon(QIcon("frontend/assets/settings.svg"))
        self.settings_btn.setFixedSize(40, 40)
        self.settings_btn.setIconSize(QSize(30, 30))
        self.layout.addWidget(self.settings_btn)

        buttons_container = QWidget()
        buttons_layout = QHBoxLayout(buttons_container)
        buttons_layout.setContentsMargins(0, 10, 0, 0)
        buttons_layout.addWidget(self.profile_btn)
        buttons_layout.addSpacing(10)
        buttons_layout.addWidget(self.settings_btn)

        self.layout.addWidget(buttons_container)

    def set_title(self, text: str):
        self.title_label.setText(text)
    
    def show_profile_menu(self):
        menu = QMenu(self)
        menu.addAction("Profile")
        menu.addSeparator()
        menu.addAction("Logout")

        menu.exec(self.profile_btn.mapToGlobal(
            self.profile_btn.rect().bottomLeft()
        ))