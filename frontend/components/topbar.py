from PySide6.QtCore import Qt, QSize, QPoint, Signal
from PySide6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton, QMenu
from PySide6.QtGui import QIcon
from frontend.core.session import session

class Topbar(QWidget):

    logout_requested = Signal()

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
        self.profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.profile_btn.setIcon(QIcon("frontend/assets/profile.svg"))
        self.profile_btn.setFixedSize(45, 45)
        self.profile_btn.setIconSize(QSize(35, 35))
        self.profile_btn.clicked.connect(self.show_profile_menu)
        
        self.profile_name = QLabel(session.employee_id) # TEMP
        self.profile_name.setObjectName("profile_name")

        profile_container = QWidget()
        profile_layout = QHBoxLayout(profile_container)
        profile_layout.setContentsMargins(0, 0, 0, 0)
        profile_layout.setSpacing(8)

        profile_layout.addWidget(self.profile_name)
        profile_layout.addWidget(self.profile_btn)

        self.layout.addSpacing(10)

        self.settings_btn = QPushButton()
        self.settings_btn.setObjectName("topbar_settings_btn")
        self.settings_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.settings_btn.setIcon(QIcon("frontend/assets/settings.svg"))
        self.settings_btn.setFixedSize(45, 45)
        self.settings_btn.setIconSize(QSize(35, 35))

        self.settings_btn.clicked.connect(self.show_settings_menu)

        buttons_container = QWidget()
        buttons_layout = QHBoxLayout(buttons_container)
        buttons_layout.setContentsMargins(0, 15, 0, 0)
        buttons_layout.addWidget(profile_container)
        buttons_layout.addSpacing(10)
        buttons_layout.addWidget(self.settings_btn)

        self.layout.addWidget(buttons_container)

    def set_title(self, text: str):
        self.title_label.setText(text)
    
    def show_profile_menu(self):
        profile_menu = QMenu(self)

        profile_action = profile_menu.addAction("Profile")
        change_password_action = profile_menu.addAction("Change Password")

        profile_menu.addSeparator()

        logout_action = profile_menu.addAction("Logout")

        action = profile_menu.exec(
            self.profile_btn.mapToGlobal(
                self.profile_btn.rect().bottomLeft()
            ) + QPoint(-65, 5)
        )

        if action == profile_action:
            self.open_profile()

        elif action == change_password_action:
            self.change_password()

        elif action == logout_action:
            self.logout()

    def logout(self):
        self.logout_requested.emit()
        
    def show_settings_menu(self):
        settings_menu = QMenu(self)

        settings_menu.addAction("Preferences")
        settings_menu.addAction("Settings")
        settings_menu.addSeparator()
        settings_menu.addAction("About SWIMS")

        settings_menu.exec(
            self.settings_btn.mapToGlobal(
                self.settings_btn.rect().bottomLeft()
            ) + QPoint(-65, 5)
        )
