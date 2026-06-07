import sys
from frontend.dashboard import MainWindow
from PySide6.QtGui import QIcon
from PySide6 import QtCore
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, 
    QLineEdit, QPushButton,
)
from PySide6.QtCore import QTimer
from frontend.style import LOGIN_STYLE
from shared.schemas import Login
import requests

class LoginWindow(QWidget):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success

        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setFixedSize(400, 450)
        self.setWindowIcon(QIcon("frontend/assets/TEMP_ICON.ico"))

        self.layout = QVBoxLayout()
        self.username_group = QVBoxLayout()
        self.pw_group = QVBoxLayout()

        self.setup_ui()
        self.setup_layout()
        self.connect_signals()
        self.setLayout(self.layout)
        self.main_label.setStyleSheet("font-size: 32px; font-weight: 800;") # TODO: merge this with style.py (need to setObjectname) 
        self.setStyleSheet(LOGIN_STYLE)
        self.placeholder()
    
    def setup_ui(self):
        self.main_label = QLabel("Login")
        self.main_label.setAlignment(QtCore.Qt.AlignCenter)

        self.username_label = QLabel("IDENTIFICATION NUMBER")
        self.username_input = QLineEdit()
    
        self.pw_label = QLabel("PASSWORD")
        self.pw_input = QLineEdit()
        self.pw_input.setEchoMode(QLineEdit.Password)

        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red; font-size: 12px;")
        self.error_label.setAlignment(QtCore.Qt.AlignCenter)

        self.login_button = QPushButton("Login")

    def setup_layout(self):
        self.layout.setSpacing(10)
        self.layout.setContentsMargins(40, 60, 40, 60)

        self.layout.addWidget(self.main_label)
        self.layout.addSpacing(25)

        self.username_group.setSpacing(5)
        self.username_group.setContentsMargins(0, 0, 0, 0)
        self.username_group.addWidget(self.username_label)
        self.username_group.addWidget(self.username_input)

        self.layout.addLayout(self.username_group)

        self.layout.addSpacing(25)

        self.pw_group.setSpacing(5)
        self.pw_group.setContentsMargins(0, 0, 0, 0)
        self.pw_group.addWidget(self.pw_label)
        self.pw_group.addWidget(self.pw_input)

        self.layout.addLayout(self.pw_group)

        self.layout.addSpacing(25)
        self.layout.addWidget(self.error_label)
        self.layout.addWidget(self.login_button)
        
    def connect_signals(self):
        self.username_input.returnPressed.connect(self.pw_input.setFocus)
        self.pw_input.returnPressed.connect(self.handle_login)
        self.login_button.clicked.connect(self.handle_login)

    def placeholder(self):
        self.username_input.setPlaceholderText("Enter ID number")
        self.pw_input.setPlaceholderText("Enter password")

    def handle_login(self):
        username = self.username_input.text()
        password = self.pw_input.text()

        
        result = requests.post( 
            url="http://127.0.0.1:8000/employees/login",               
            json=Login(
                id=username,
                password=password
            ).model_dump()

        )

        if result: # TEMPORARY
            self.error_label.setText("")
            self.username_input.setStyleSheet("")
            self.pw_input.setStyleSheet("")

            self.on_login_success()
            self.close()

        else:
            self.error_label.setText("Invalid credentials")

            # make inputs red
            self.username_input.setStyleSheet("""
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
        self.username_input.setStyleSheet("")
        self.pw_input.setStyleSheet("")   

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    def open_main():
        global main_win
        main_win = MainWindow()
        main_win.show()

    window = LoginWindow(open_main)
    window.show()

    sys.exit(app.exec())