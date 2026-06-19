# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'warehousedialog_fin.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(623, 464)
        Dialog.setStyleSheet(u"QDialog#Dialog{\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QFrame#card{\n"
" background-color: #121212;\n"
"    border: 1px solid rgb(55, 55, 55);\n"
"    border-radius: 12px;\n"
"}\n"
"\n"
"QFrame#header_frame{\n"
" background-color: #A38A53;\n"
"\n"
"    border-top-left-radius: 12px;\n"
"    border-top-right-radius: 12px;\n"
"\n"
"    border-bottom-left-radius: 0px;\n"
"    border-bottom-right-radius: 0px;\n"
"}\n"
"\n"
"QFrame#body {\n"
" background-color: #121212;\n"
"\n"
"    border-bottom-left-radius: 12px;\n"
"    border-bottom-right-radius: 12px;\n"
"}\n"
"\n"
"QLabel#title_2 {\n"
"    color: #F4F4F4;\n"
"    font-size: 20px;\n"
"    font-weight: 700;\n"
"}\n"
"\n"
"\n"
"QLabel {\n"
"    color: #F4F4F4;\n"
"    font-size: 14px;\n"
"	font-weight: 700;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    min-height: 40px;\n"
"    max-height: 40px;\n"
"\n"
"    background-color: #1E1E1E;\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #2E2E2E;\n"
"    border-left: 3px solid #fda528;\n"
"    border-radius:"
                        " 6px;\n"
"\n"
"    padding-left: 12px;\n"
"    padding-right: 12px;\n"
"\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #fda528;\n"
"    border-left: 3px solid #fda528;\n"
"}\n"
"\n"
"QComboBox {\n"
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
"    borde"
                        "r: 1px solid #2E2E2E;\n"
"    selection-background-color: #A38A53;\n"
"    selection-color: white;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QPushButton#save_btn {\n"
"    min-width: 100px;\n"
"    max-width: 100px;\n"
"\n"
"    min-height: 42px;\n"
"    max-height: 42px;\n"
"\n"
"    background-color: #fda528;\n"
"    color: #121212;\n"
"\n"
"    border: 1px solid #fda528;\n"
"    border-radius: 6px;\n"
"\n"
"    font-size: 14px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QPushButton#save_btn:hover {\n"
"    background-color: #ffb84d;\n"
"    border: 1px solid #ffb84d;\n"
"}\n"
"\n"
"QPushButton#save_btn:pressed {\n"
"    background-color: #ffc978;\n"
"    border: 1px solid #ffc978;\n"
"}\n"
"\n"
"\n"
"QPushButton#cancel_btn {\n"
"    min-width: 100px;\n"
"    max-width: 100px;\n"
"\n"
"    min-height: 42px;\n"
"    max-height: 42px;\n"
"\n"
"    background-color: rgb(157, 157, 157);\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #3A3A3A;\n"
"    border-radius: 6px;\n"
"\n"
"    font-size: 14px;\n"
"    f"
                        "ont-weight: 600;\n"
"}\n"
"\n"
"QPushButton#cancel_btn:hover {\n"
"    background-color: rgb(138, 138, 138);\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #5A5A5A;\n"
"}\n"
"\n"
"QPushButton#cancel_btn:pressed {\n"
"    background-color: rgb(113, 113, 113);\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #5A5A5A;\n"
"}\n"
"\n"
"QFrame#frame_2{\n"
"background-color:  #A38A53; \n"
"border-radius: 12px;\n"
"}")
        self.horizontalLayout = QHBoxLayout(Dialog)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.card = QFrame(Dialog)
        self.card.setObjectName(u"card")
        self.card.setFrameShape(QFrame.StyledPanel)
        self.card.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.card)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.header_frame = QFrame(self.card)
        self.header_frame.setObjectName(u"header_frame")
        self.header_frame.setMinimumSize(QSize(0, 65))
        self.header_frame.setMaximumSize(QSize(16777215, 65))
        self.header_frame.setStyleSheet(u"")
        self.header_frame.setFrameShape(QFrame.StyledPanel)
        self.header_frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.header_frame)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.title_2 = QLabel(self.header_frame)
        self.title_2.setObjectName(u"title_2")
        self.title_2.setAlignment(Qt.AlignCenter)

        self.verticalLayout_2.addWidget(self.title_2)


        self.verticalLayout.addWidget(self.header_frame)

        self.body = QFrame(self.card)
        self.body.setObjectName(u"body")
        self.body.setFrameShape(QFrame.StyledPanel)
        self.body.setFrameShadow(QFrame.Raised)
        self.nameenter = QLineEdit(self.body)
        self.nameenter.setObjectName(u"nameenter")
        self.nameenter.setGeometry(QRect(0, 40, 599, 42))
        self.status = QLabel(self.body)
        self.status.setObjectName(u"status")
        self.status.setGeometry(QRect(0, 90, 599, 51))
        self.status_combobox = QComboBox(self.body)
        self.status_combobox.addItem("")
        self.status_combobox.addItem("")
        self.status_combobox.setObjectName(u"status_combobox")
        self.status_combobox.setGeometry(QRect(0, 130, 599, 42))
        self.widget = QWidget(self.body)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(0, 290, 599, 66))
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer = QSpacerItem(120, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.save_btn = QPushButton(self.widget)
        self.save_btn.setObjectName(u"save_btn")

        self.horizontalLayout_2.addWidget(self.save_btn)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_3)

        self.cancel_btn = QPushButton(self.widget)
        self.cancel_btn.setObjectName(u"cancel_btn")

        self.horizontalLayout_2.addWidget(self.cancel_btn)

        self.horizontalSpacer_2 = QSpacerItem(120, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)

        self.warehousename = QLabel(self.body)
        self.warehousename.setObjectName(u"warehousename")
        self.warehousename.setGeometry(QRect(0, -3, 599, 50))
        self.entercapacity = QLineEdit(self.body)
        self.entercapacity.setObjectName(u"entercapacity")
        self.entercapacity.setGeometry(QRect(0, 220, 599, 42))
        self.capacity = QLabel(self.body)
        self.capacity.setObjectName(u"capacity")
        self.capacity.setGeometry(QRect(0, 180, 599, 50))

        self.verticalLayout.addWidget(self.body)


        self.horizontalLayout.addWidget(self.card)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.title_2.setText(QCoreApplication.translate("Dialog", u"Add Warehouse", None))
        self.nameenter.setPlaceholderText(QCoreApplication.translate("Dialog", u"Enter warehouse name", None))
        self.status.setText(QCoreApplication.translate("Dialog", u"Status", None))
        self.status_combobox.setItemText(0, QCoreApplication.translate("Dialog", u"Active", None))
        self.status_combobox.setItemText(1, QCoreApplication.translate("Dialog", u"Inactive", None))

        self.save_btn.setText(QCoreApplication.translate("Dialog", u"SAVE", None))
        self.cancel_btn.setText(QCoreApplication.translate("Dialog", u"CANCEL", None))
        self.warehousename.setText(QCoreApplication.translate("Dialog", u"Warehouse Name", None))
        self.entercapacity.setPlaceholderText(QCoreApplication.translate("Dialog", u"Enter warehouse capacity", None))
        self.capacity.setText(QCoreApplication.translate("Dialog", u"Capacity", None))
    # retranslateUi

