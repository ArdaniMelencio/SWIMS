# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'stock_movement.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QHeaderView,
    QSizePolicy, QTableView, QVBoxLayout, QWidget)

class Ui_Stock_Movement(object):
    def setupUi(self, Stock_Movement):
        if not Stock_Movement.objectName():
            Stock_Movement.setObjectName(u"Stock_Movement")
        Stock_Movement.resize(847, 378)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Stock_Movement.sizePolicy().hasHeightForWidth())
        Stock_Movement.setSizePolicy(sizePolicy)
        Stock_Movement.setStyleSheet(u"")
        self.verticalLayout_2 = QVBoxLayout(Stock_Movement)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.table_frame = QFrame(Stock_Movement)
        self.table_frame.setObjectName(u"table_frame")
        sizePolicy.setHeightForWidth(self.table_frame.sizePolicy().hasHeightForWidth())
        self.table_frame.setSizePolicy(sizePolicy)
        self.table_frame.setMaximumSize(QSize(16777215, 16777215))
        self.table_frame.setStyleSheet(u"QFrame#table_frame {\n"
"    background-color: rgb(34,34,34);\n"
"    border: 1px solid rgb(60,60,60);\n"
"    border-radius: 12px;\n"
"}")
        self.table_frame.setFrameShape(QFrame.StyledPanel)
        self.table_frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.table_frame)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.stock_movement_view = QTableView(self.table_frame)
        self.stock_movement_view.setObjectName(u"stock_movement_view")
        self.stock_movement_view.setStyleSheet(u"QTableView {\n"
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
"	font-size: 12px;\n"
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
        self.stock_movement_view.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.stock_movement_view.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.stock_movement_view.horizontalHeader().setVisible(False)
        self.stock_movement_view.horizontalHeader().setStretchLastSection(True)
        self.stock_movement_view.verticalHeader().setVisible(False)

        self.verticalLayout.addWidget(self.stock_movement_view)


        self.verticalLayout_2.addWidget(self.table_frame)


        self.retranslateUi(Stock_Movement)

        QMetaObject.connectSlotsByName(Stock_Movement)
    # setupUi

    def retranslateUi(self, Stock_Movement):
        Stock_Movement.setWindowTitle(QCoreApplication.translate("Stock_Movement", u"Form", None))
    # retranslateUi

