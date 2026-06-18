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
        self.frame.setGeometry(QRect(20, 10, 201, 71))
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
        self.combobox_prodinv.setObjectName(u"combobox_prodinv")
        self.combobox_prodinv.setGeometry(QRect(20, 10, 161, 42))
        font = QFont()
        self.combobox_prodinv.setFont(font)
        self.combobox_prodinv.setStyleSheet(u"QComboBox {\n"
"    min-height: 40px;\n"
"    max-height: 40px;\n"
"\n"
"    background-color: #1E1E1E;\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #2E2E2E;\n"
"    border-left: 3px solid #fda528;\n"
"    border-radius: 6px;\n"
"\n"
"    padding-left: 12px;\n"
"    padding-right: 32px;\n"
"\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    border: 1px solid #fda528;\n"
"    border-left: 3px solid #fda528;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    border: none;\n"
"    width: 32px;\n"
"    background: transparent;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(frontend/assets/dropdown_icon.svg);\n"
"    width: 12px;\n"
"    height: 12px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #1E1E1E;\n"
"    color: #F4F4F4;\n"
"    border: 1px solid #2E2E2E;\n"
"    selection-background-color: #A38A53;\n"
"    selection-color: #FFFFFF;\n"
"    padding: 4px;\n"
"    font-size: 14px;\n"
"}")

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.combobox_prodinv.setItemText(0, QCoreApplication.translate("Form", u"All Products", None))
        self.combobox_prodinv.setItemText(1, QCoreApplication.translate("Form", u"In Stock", None))
        self.combobox_prodinv.setItemText(2, QCoreApplication.translate("Form", u"Low Stock", None))
        self.combobox_prodinv.setItemText(3, QCoreApplication.translate("Form", u"Out of Stock", None))

    # retranslateUi

