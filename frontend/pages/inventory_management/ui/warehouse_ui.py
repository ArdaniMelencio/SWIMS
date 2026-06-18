# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'warehouse.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QPushButton,
    QSizePolicy, QSpacerItem, QTableView, QVBoxLayout,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1117, 754)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setSpacing(12)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.header = QWidget(Form)
        self.header.setObjectName(u"header")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.header.sizePolicy().hasHeightForWidth())
        self.header.setSizePolicy(sizePolicy)
        self.header.setMinimumSize(QSize(0, 60))
        self.header.setMaximumSize(QSize(16777215, 150))
        self.header.setBaseSize(QSize(0, 0))
        self.horizontalLayout = QHBoxLayout(self.header)
        self.horizontalLayout.setSpacing(15)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(50, 5, 50, 5)
        self.back_btn = QPushButton(self.header)
        self.back_btn.setObjectName(u"back_btn")
        self.back_btn.setStyleSheet(u"QPushButton {\n"
"    min-width: 85px;\n"
"    max-width: 85px;\n"
"\n"
"    min-height: 35px;\n"
"    max-height: 35px;\n"
"\n"
"    background-color: #2A2A2A;\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #3A3A3A;\n"
"    border-radius: 6px;\n"
"\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#back_btn:hover {\n"
"    background-color: #4A4A4A;\n"
"    color: #F4F4F4;\n"
"    border: 1px solid #5A5A5A;\n"
"}\n"
"\n"
"QPushButton#back_btn:pressed {\n"
"    background-color: #3D3D3D;\n"
"    color: #F4F4F4;\n"
"    border: 1px solid #5A5A5A;\n"
"}")

        self.horizontalLayout.addWidget(self.back_btn)

        self.horizontalSpacer = QSpacerItem(362, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.addwarehouse = QPushButton(self.header)
        self.addwarehouse.setObjectName(u"addwarehouse")
        self.addwarehouse.setStyleSheet(u"QPushButton {\n"
"    min-height: 42px;\n"
"    max-height: 42px;\n"
"	min-width: 130px;\n"
"	max-width: 130px;\n"
"\n"
"    background-color: rgb(253, 165, 40);\n"
"    color: rgb(34, 34, 34);\n"
"\n"
"    border: none;\n"
"    border-radius: 12px;\n"
"\n"
"    padding-left: 12px;\n"
"    padding-right: 12px;\n"
"\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #ffb84d;\n"
"    \n"
"\n"
"    border: 1px solid #fda528;\n"
"    border-left: 3px solid #fda528;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #ffc978;;\n"
"    color: #121212;\n"
"\n"
"    border: 1px solid #ffbc5c;\n"
"    border-left: 3px solid #fda528;\n"
"}y")

        self.horizontalLayout.addWidget(self.addwarehouse)


        self.verticalLayout.addWidget(self.header)

        self.warehousetable = QTableView(Form)
        self.warehousetable.setObjectName(u"warehousetable")
        self.warehousetable.setStyleSheet(u"QTableView {\n"
"    background-color: transparent;\n"
"	border: none;\n"
"    gridline-color: rgb(55, 55, 55);\n"
"    color: rgb(230, 230, 230);\n"
"	text-align: center;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"   background-color:  #A38A53; \n"
"    color: rgb(244, 246, 252);\n"
"    font-weight: bold;\n"
"	font-size: 11pt;\n"
"    padding: 12px;\n"
"    border: 1px solid rgb(42, 42, 42);\n"
"  \n"
"  \n"
"}\n"
"\n"
"QTableView::item {\n"
"    padding: 8px;\n"
"    border: none;\n"
"}\n"
"\n"
"QTableView::item:hover {\n"
"    background-color: rgb(45, 45, 45);\n"
"}\n"
"\n"
"QTableView::item:selected {\n"
"    background-color: rgb(55, 55, 55);\n"
"    color: white;\n"
"}\n"
"\n"
"QTableView::viewport {\n"
"    background: transparent;\n"
"}\n"
"  QHeaderView::section:horizontal:first\n"
" { border-top-left-radius: 10px; }\n"
"QHeaderView::section:horizontal:last \n"
"{ border-top-right-radius: 10px; }")

        self.verticalLayout.addWidget(self.warehousetable)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.back_btn.setText(QCoreApplication.translate("Form", u"\u2190 Back", None))
        self.addwarehouse.setText(QCoreApplication.translate("Form", u"+ Add Warehouse", None))
    # retranslateUi

