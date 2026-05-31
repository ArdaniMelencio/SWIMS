GLOBAL_STYLE = """
QWidget {
    background-color: #121212;
    color: #F0F0F0;
}
"""

MAIN_STYLE = """
QStackedWidget#mainPages {
    background-color: #2B2B2B;
}

QStackedWidget#mainPages > QWidget {
    background-color: #2b2b2b;
}
"""

LOGIN_STYLE = """

QLabel#mainLabel{
    font-weight: 900;
    font-family: Montserrat;
    font-size: 32px;
    color: #E3E3E3;
}

QWidget {
    background-color: #121212;
    color: #ffffff;
}

QLineEdit {
    padding: 10px;
    padding-left: 2px;
    font-size: 14px;
    border: 1px solid #2a2a2a;
    border-left: 3px solid #FFD8A1;
    background-color: #1e1e1e;
    color: #ffffff;
    border-radius: 5px;
}

QLineEdit:focus {
    border: 1px solid #ffbd59;
    background-color: #252525;
    border-left: 3px solid #fda528;
}

QLineEdit::placeholder {
    color: #777777;
}

QLineEdit:hover {
    background-color: #202020;
    border: 1px solid #ffbd59;
    border-left: 3px solid #fda528;
}

QPushButton {
    background-color: #fda528;
    color: #E3E3E3;
    border: none;
    padding: 10px;
    border-radius: 6px;
    font-size: 14px;
    font-weight: bold;
    font-family: Verdana;
}

QPushButton:hover {
    background-color: #FFB64F;
}

QPushButton:pressed {
    background-color: #1f1f1f;
}
"""

SIDEBAR_STYLE = """
QWidget#sidebar {
    background-color: #121212;
}

QWidget#sidebar * {
    background-color: transparent;
}

QWidget#sidebar QLabel {
    background-color: transparent;
}

QWidget#sidebar QFrame {
    background-color: transparent;
}

QWidget#sidebar QPushButton {
    background-color: transparent;
    color: white;
    padding: 12px;
    text-align: left;
    border: none;
    font-size: 14px;
}

QWidget#sidebar QPushButton:hover {
    background-color: #2a2a2a;
}

QLabel#swims_label {
    font-weight: 900;
    font-size: 18px;
    color: #D4D4D4;
    background-color: transparent;
}
"""