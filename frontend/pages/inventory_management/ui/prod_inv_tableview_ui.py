# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'prod_inv_tableview.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHeaderView, QSizePolicy,
    QTableView, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1011, 589)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Form.sizePolicy().hasHeightForWidth())
        Form.setSizePolicy(sizePolicy)
        self.verticalLayout_2 = QVBoxLayout(Form)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.table_frame = QFrame(Form)
        self.table_frame.setObjectName(u"table_frame")
        self.table_frame.setStyleSheet(u"QFrame#table_frame {\n"
"    background-color: rgb(34,34,34);\n"
"    border: 1px solid rgb(60,60,60);\n"
"    border-radius: 12px;\n"
"}")
        self.table_frame.setFrameShape(QFrame.StyledPanel)
        self.table_frame.setFrameShadow(QFrame.Raised)
        self.inv_table = QTableView(self.table_frame)
        self.inv_table.setObjectName(u"inv_table")
        self.inv_table.setGeometry(QRect(2, 2, 981, 561))
        self.inv_table.setStyleSheet(u"QTableView {\n"
"    background-color: transparent;\n"
"	border: none;\n"
"    gridline-color: rgb(55, 55, 55);\n"
"    color: rgb(230, 230, 230);\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgb(148, 128, 82);\n"
"    color: rgb(244, 246, 252);\n"
"    font-weight: 600;\n"
"	font-size: 11pt;\n"
"    padding: 10px;\n"
"    border: 1px solid rgb(42, 42, 42);\n"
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

        self.verticalLayout_2.addWidget(self.table_frame)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
    # retranslateUi

