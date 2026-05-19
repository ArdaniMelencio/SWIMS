LOGIN_STYLE = """
QWidget {
    background-color: #121212;
    color: #ffffff;
}

QLabel {
    font-weight: 800;
    font-size: 16px;
    font-family: "Consolas";
    letter-spacing: 1px;
    color: #ffffff;
    margin-bottom: 2px;
}

QLineEdit {
    padding: 10px;
    font-size: 14px;
    border: 1px solid #2a2a2a;
    background-color: #1e1e1e;
    color: #ffffff;
}

QLineEdit:focus {
    border: 1px solid #ffbd59;
    background-color: #252525;
}

QLineEdit::placeholder {
    color: #777777;
}

QLineEdit:hover {
    background-color: #202020;
    border: 1px solid #ffbd59;
}

QPushButton {
    background-color: #2a2a2a;
    color: white;
    border: none;
    padding: 10px;
    border-radius: 6px;
}

QPushButton:hover {
    background-color: #3a3a3a;
}

QPushButton:pressed {
    background-color: #1f1f1f;
}
"""

SIDEBAR_STYLE = """
QWidget {
    background-color: #1a1a1a;
}

QPushButton {
    background-color: transparent;
    color: white;
    padding: 10px;
    text-align: left;
    border: none;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #2a2a2a;
}

QPushButton:pressed {
    background-color: #111111;
}
"""