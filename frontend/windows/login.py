from PySide6.QtGui import QIcon, QAction
from PySide6 import QtCore
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, 
    QLineEdit, QPushButton
)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtSvgWidgets import QSvgWidget
from shared.schemas import Login
import requests

class LoginWindow(QWidget):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success

        # self.setWindowFlags(QtCore.Qt.FramelessWindowHint) # <--- is this deprecated?
        self.setFixedSize(400, 450)
        self.setWindowIcon(QIcon("frontend/assets/logo.svg")) 

        self.layout = QVBoxLayout()
        self.empid_group = QVBoxLayout()
        self.pw_group = QVBoxLayout()

        self.setup_ui()
        self.connect_signals()
        self.setLayout(self.layout)
        self.placeholder()
    
    def setup_ui(self):
        self.setup_labels()
        self.setup_inputs()
        self.setup_buttons()
        self.setup_actions()
        self.setup_layout()
        
    def setup_labels(self):
        self.logo = QSvgWidget("frontend/assets/logotext.svg")
        self.logo.setFixedSize(200, 200)

        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red; font-size: 12px;")
        self.error_label.setAlignment(QtCore.Qt.AlignCenter)

        self.forgot_label = QLabel('Forgot Password? TENTATIVE')
        self.forgot_label.setOpenExternalLinks(True)

    def setup_inputs(self):
        self.empid_input = QLineEdit()
        self.empid_input.setObjectName("empidInput")
        self.emp_icon = QIcon("frontend/assets/emp_icon.svg")
        self.empid_input.addAction(self.emp_icon, QLineEdit.LeadingPosition)

        self.pw_input = QLineEdit()
        self.pw_input.setEchoMode(QLineEdit.Password)
        self.pw_icon = QIcon("frontend/assets/pw_icon.svg")
        self.pw_input.addAction(self.pw_icon, QLineEdit.LeadingPosition)

    def setup_buttons(self):
        self.login_button = QPushButton("Sign In")
    
    def setup_actions(self):
        self.visible_action = QAction(QIcon("frontend/assets/eye_off.svg"), "", self)
        self.visible_action.setCheckable(True)
        self.visible_action.toggled.connect(self.toggle_password)
        self.pw_input.addAction(self.visible_action, QLineEdit.TrailingPosition)

    def setup_layout(self):
        self.layout.setContentsMargins(40, 0, 40, 60)

        self.layout.addWidget(self.logo, alignment=Qt.AlignCenter)
        self.layout.addSpacing(25)

        self.empid_group.setSpacing(5)
        self.empid_group.setContentsMargins(0, 0, 0, 0)
        self.empid_group.addWidget(self.empid_input)

        self.layout.addLayout(self.empid_group)

        self.layout.addSpacing(15)

        self.pw_group.setContentsMargins(0, 0, 0, 0)
        self.pw_group.addWidget(self.pw_input)

        self.layout.addLayout(self.pw_group)

        self.layout.addWidget(self.forgot_label)

        self.layout.addWidget(self.error_label)
        self.layout.addWidget(self.login_button)
        
    def connect_signals(self):
        self.empid_input.returnPressed.connect(self.pw_input.setFocus)
        self.pw_input.returnPressed.connect(self.handle_login)
        self.login_button.clicked.connect(self.handle_login)

    def placeholder(self):
        self.empid_input.setPlaceholderText("Enter Employee ID")
        self.pw_input.setPlaceholderText("Enter Password")

    def toggle_password(self, checked):
        if checked:
            self.pw_input.setEchoMode(QLineEdit.Normal)
            self.visible_action.setIcon(QIcon("frontend/assets/eye_on.svg"))
        else:
            self.pw_input.setEchoMode(QLineEdit.Password)
            self.visible_action.setIcon(QIcon("frontend/assets/eye_off.svg"))

    def handle_login(self):
        self.error_label.setText("")
        self.empid_input.setStyleSheet("")
        self.pw_input.setStyleSheet("")

        self.on_login_success()
        self.close()
        empid = self.empid_input.text()
        password = self.pw_input.text()

        result = requests.post( # Change to zeroconf url and request handler as soon as possible
            url="http://127.0.0.1:8000/system/employees/auth/login",               
            json=Login(
                id=empid,
                pwd_hash=password
            ).model_dump()

        )

        if result: # TEMPORARY
            self.error_label.setText("")
            self.empid_input.setStyleSheet("")
            self.pw_input.setStyleSheet("")

            self.on_login_success()
            self.close()

        else:
            self.error_label.setText("Invalid credentials. Try Again")

            self.empid_input.setStyleSheet("""
                border: 1px solid red;
                background-color: #1e1e1e;
            """)

            self.pw_input.setStyleSheet("""
                border: 1px solid red;
                background-color: #1e1e1e;
            """)

            self.pw_input.clear()
            self.pw_input.setFocus()

            QTimer.singleShot(1200, self.clear_error_style)

    def clear_error_style(self):
        self.error_label.setText("")
        self.empid_input.setStyleSheet("")
        self.pw_input.setStyleSheet("")   