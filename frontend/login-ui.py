import sys

from PySide6 import QtCore
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, 
    QLineEdit, QPushButton, QMessageBox,
)


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setFixedSize(400, 200)

        layout = QVBoxLayout()

        self.username_label = QLabel("Identification Number")
        self.username_input = QLineEdit()
        layout.addWidget(self.username_label)
        layout.addWidget(self.username_input)

        self.pw_label = QLabel("Password")
        self.pw_input = QLineEdit()
        self.pw_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.pw_label)
        layout.addWidget(self.pw_input)

        self.login_button = QPushButton("Login")
        self.login_button.clicked.connect(self.handle_login)
        layout.addWidget(self.login_button)

        self.setLayout(layout)

        self.styling()
        self.placeholder()

    def placeholder(self):
        self.username_input.setPlaceholderText("Enter ID number")
        self.pw_input.setPlaceholderText("Enter password")

    def styling(self):
        self.username_label.setStyleSheet('''
            font-weight: 800; 
            font-size: 16px;
        ''')
        self.pw_label.setStyleSheet('''
            font-weight: 800; 
            font-size: 16px;
        ''')

    def handle_login(self):
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())