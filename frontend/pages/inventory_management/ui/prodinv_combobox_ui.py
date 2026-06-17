# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'prodinv_combobox.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1124, 96)
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(20, 10, 191, 49))
        self.frame.setStyleSheet(u"QFrame{\n"
"background-color: transparent;\n"
"border: none; }")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.combobox_prodinv = QComboBox(self.frame)
        self.combobox_prodinv.addItem("")
        self.combobox_prodinv.addItem("")
        self.combobox_prodinv.addItem("")
        self.combobox_prodinv.addItem("")
        self.combobox_prodinv.addItem("")
        self.combobox_prodinv.setObjectName(u"combobox_prodinv")
        self.combobox_prodinv.setGeometry(QRect(20, 10, 149, 33))
        font = QFont()
        font.setPointSize(10)
        self.combobox_prodinv.setFont(font)
        self.combobox_prodinv.setStyleSheet(u"QComboBox {\n"
"    background-color: #252525;\n"
"    color: white;\n"
"\n"
"    border: 1px solid white;\n"
"    border-radius: 3px;\n"
"\n"
"    padding: 4px 8px;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    border: 1px solid #F0CB76;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    border: none;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #252525;\n"
"    color: white;\n"
"\n"
"    border: 1px solid white;\n"
"\n"
"    selection-background-color: #F0CB76;\n"
"    selection-color: black;\n"
"	font-size: 10px\n"
"}\n"
"QComboBox::down-arrow {\n"
"    image: url(frontend/assets/dropdown.svg);\n"
"    width: 12px;\n"
"    height: 12px;\n"
"}")

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.combobox_prodinv.setItemText(0, QCoreApplication.translate("Form", u"All Products", None))
        self.combobox_prodinv.setItemText(1, QCoreApplication.translate("Form", u"Tallow Cream", None))
        self.combobox_prodinv.setItemText(2, QCoreApplication.translate("Form", u"Tallow Day Cream", None))
        self.combobox_prodinv.setItemText(3, QCoreApplication.translate("Form", u"Tallow Facial Wash", None))
        self.combobox_prodinv.setItemText(4, QCoreApplication.translate("Form", u"Hair Density Spray", None))

    # retranslateUi

