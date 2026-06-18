# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'reportpage.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QTableView,
    QVBoxLayout, QWidget)

class Ui_ReportPage(object):
    def setupUi(self, ReportPage):
        if not ReportPage.objectName():
            ReportPage.setObjectName(u"ReportPage")
        ReportPage.resize(1115, 934)
        ReportPage.setStyleSheet(u"QWidget {\n"
"background-color: transparent;\n"
"}\n"
"\n"
"")
        self.horizontalLayout_2 = QHBoxLayout(ReportPage)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(5)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.headerframe = QFrame(ReportPage)
        self.headerframe.setObjectName(u"headerframe")
        self.headerframe.setMinimumSize(QSize(0, 71))
        self.headerframe.setMaximumSize(QSize(16777215, 60))
        self.headerframe.setStyleSheet(u"QFrame {\n"
"background-color: transparent;\n"
"border: none;\n"
"}")
        self.headerframe.setFrameShape(QFrame.StyledPanel)
        self.headerframe.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.headerframe)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.combobox_report = QComboBox(self.headerframe)
        self.combobox_report.addItem("")
        self.combobox_report.addItem("")
        self.combobox_report.setObjectName(u"combobox_report")
        font = QFont()
        self.combobox_report.setFont(font)
        self.combobox_report.setStyleSheet(u"QComboBox {\n"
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

        self.horizontalLayout.addWidget(self.combobox_report)

        self.export_button = QPushButton(self.headerframe)
        self.export_button.setObjectName(u"export_button")
        font1 = QFont()
        font1.setBold(True)
        self.export_button.setFont(font1)
        self.export_button.setStyleSheet(u"QPushButton {\n"
"    min-height: 42px;\n"
"    max-height: 42px;\n"
"	min-width: 100px;\n"
"	max-width: 100px;\n"
"\n"
"    background-color: rgb(253, 165, 40);\n"
"    color: #F4F4F4;\n"
"\n"
"    border: 1px solid #2E2E2E;\n"
"    border-left: 3px solid #fda528;\n"
"    border-radius: 6px;\n"
"\n"
"    padding-left: 12px;\n"
"    padding-right: 12px;\n"
"\n"
"    font-size: 14px;\n"
"    font-weight: 600;\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #fda528;\n"
"    color: #121212;\n"
"\n"
"    border: 1px solid #fda528;\n"
"    border-left: 3px solid #fda528;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #ffbc5c;\n"
"    color: #121212;\n"
"\n"
"    border: 1px solid #ffbc5c;\n"
"    border-left: 3px solid #fda528;\n"
"}")

        self.horizontalLayout.addWidget(self.export_button)

        self.horizontalSpacer = QSpacerItem(248, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addLayout(self.horizontalLayout)


        self.verticalLayout.addWidget(self.headerframe)

        self.scrollArea = QScrollArea(ReportPage)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 1071, 814))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.scrollAreaWidgetContents.sizePolicy().hasHeightForWidth())
        self.scrollAreaWidgetContents.setSizePolicy(sizePolicy)
        self.horizontalLayout_4 = QHBoxLayout(self.scrollAreaWidgetContents)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.card_frame = QFrame(self.scrollAreaWidgetContents)
        self.card_frame.setObjectName(u"card_frame")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.card_frame.sizePolicy().hasHeightForWidth())
        self.card_frame.setSizePolicy(sizePolicy1)
        self.card_frame.setMinimumSize(QSize(0, 800))
        self.card_frame.setStyleSheet(u"QFrame {\n"
"background-color: #1E1E1E;;\n"
"}\n"
"")
        self.card_frame.setFrameShape(QFrame.StyledPanel)
        self.card_frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.card_frame)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")

        self.horizontalLayout_3.addLayout(self.horizontalLayout_5)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_2)

        self.gridLayout = QGridLayout()
        self.gridLayout.setSpacing(10)
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame_stockpull = QFrame(self.card_frame)
        self.frame_stockpull.setObjectName(u"frame_stockpull")
        self.frame_stockpull.setMinimumSize(QSize(420, 260))
        self.frame_stockpull.setStyleSheet(u"QFrame#frame_stockpull {\n"
"    background-color: transparent;\n"
"    border: 1px solid #3C3C3C;\n"
"    border-radius: 15px;\n"
"\n"
"}")
        self.frame_stockpull.setFrameShape(QFrame.StyledPanel)
        self.frame_stockpull.setFrameShadow(QFrame.Raised)
        self.label_9 = QLabel(self.frame_stockpull)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(170, 40, 101, 51))
        font2 = QFont()
        font2.setFamilies([u"Segoe UI"])
        font2.setPointSize(28)
        font2.setBold(True)
        self.label_9.setFont(font2)
        self.label_9.setStyleSheet(u"QLabel {\n"
"    color:#E4A853;\n"
"	background-color: transparent;\n"
"}")
        self.label_9.setAlignment(Qt.AlignCenter)
        self.label_4 = QLabel(self.frame_stockpull)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(160, 10, 114, 37))
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_4.sizePolicy().hasHeightForWidth())
        self.label_4.setSizePolicy(sizePolicy2)
        font3 = QFont()
        font3.setFamilies([u"Segoe UI"])
        font3.setPointSize(16)
        font3.setBold(True)
        self.label_4.setFont(font3)
        self.label_4.setStyleSheet(u"QLabel {\n"
"    color: #E4A853;\n"
"	background-color: transparent;\n"
"}")
        self.label_4.setAlignment(Qt.AlignCenter)
        self.table_stockpull = QTableView(self.frame_stockpull)
        self.table_stockpull.setObjectName(u"table_stockpull")
        self.table_stockpull.setGeometry(QRect(20, 140, 381, 221))
        sizePolicy.setHeightForWidth(self.table_stockpull.sizePolicy().hasHeightForWidth())
        self.table_stockpull.setSizePolicy(sizePolicy)
        self.table_stockpull.setMinimumSize(QSize(0, 220))
        self.table_stockpull.setStyleSheet(u"QTableView {\n"
"    background-color: #222222;\n"
"    color: #E6E6E6;\n"
"    border: 1px solid #3C3C3C;\n"
"    gridline-color: #373737;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #948052;\n"
"    color: #F4F6FC;\n"
"    border:  1px solid #3C3C3C;\n"
"    padding: 8px;\n"
"}")

        self.gridLayout.addWidget(self.frame_stockpull, 1, 0, 1, 1)

        self.frame_current = QFrame(self.card_frame)
        self.frame_current.setObjectName(u"frame_current")
        sizePolicy2.setHeightForWidth(self.frame_current.sizePolicy().hasHeightForWidth())
        self.frame_current.setSizePolicy(sizePolicy2)
        self.frame_current.setMinimumSize(QSize(420, 0))
        self.frame_current.setStyleSheet(u"QFrame#frame_current {\n"
"  \n"
"    background-color: transparent;\n"
"    border: 1px solid #3C3C3C;\n"
"    border-radius: 15px;\n"
"\n"
"}")
        self.frame_current.setFrameShape(QFrame.StyledPanel)
        self.frame_current.setFrameShadow(QFrame.Raised)
        self.label_2 = QLabel(self.frame_current)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(130, 10, 181, 37))
        sizePolicy2.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy2)
        self.label_2.setFont(font3)
        self.label_2.setStyleSheet(u"QLabel {\n"
"    color:  #FFD166;\n"
"	background-color: transparent;\n"
"}")
        self.label_2.setAlignment(Qt.AlignCenter)
        self.label_7 = QLabel(self.frame_current)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(140, 40, 161, 51))
        self.label_7.setFont(font2)
        self.label_7.setStyleSheet(u"QLabel {\n"
"    color: #FFD166;\n"
"	background-color: transparent;\n"
"}")
        self.label_7.setAlignment(Qt.AlignCenter)
        self.table_current = QTableView(self.frame_current)
        self.table_current.setObjectName(u"table_current")
        self.table_current.setGeometry(QRect(20, 130, 381, 221))
        sizePolicy.setHeightForWidth(self.table_current.sizePolicy().hasHeightForWidth())
        self.table_current.setSizePolicy(sizePolicy)
        self.table_current.setMinimumSize(QSize(0, 220))
        self.table_current.setStyleSheet(u"QTableView {\n"
"    background-color: #222222;\n"
"    color: #E6E6E6;\n"
"    border: 1px solid #3C3C3C;\n"
"    gridline-color: #373737;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #948052;\n"
"    color: #F4F6FC;\n"
"    border:  1px solid #3C3C3C;\n"
"    padding: 8px;\n"
"}")

        self.gridLayout.addWidget(self.frame_current, 0, 1, 1, 1)

        self.frame_stockin = QFrame(self.card_frame)
        self.frame_stockin.setObjectName(u"frame_stockin")
        sizePolicy2.setHeightForWidth(self.frame_stockin.sizePolicy().hasHeightForWidth())
        self.frame_stockin.setSizePolicy(sizePolicy2)
        self.frame_stockin.setMinimumSize(QSize(420, 260))
        self.frame_stockin.setAutoFillBackground(False)
        self.frame_stockin.setStyleSheet(u"QFrame#frame_stockin {\n"
"    background-color: transparent;\n"
"    border: 1px solid #3C3C3C;\n"
"    border-radius: 15px;\n"
"}")
        self.frame_stockin.setFrameShape(QFrame.NoFrame)
        self.frame_stockin.setFrameShadow(QFrame.Raised)
        self.label = QLabel(self.frame_stockin)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(160, 10, 114, 37))
        sizePolicy2.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy2)
        self.label.setFont(font3)
        self.label.setStyleSheet(u"QLabel {\n"
"    color: #F0CB76;\n"
"	background-color: transparent;\n"
"}")
        self.label.setAlignment(Qt.AlignCenter)
        self.label_6 = QLabel(self.frame_stockin)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(170, 40, 101, 51))
        self.label_6.setFont(font2)
        self.label_6.setStyleSheet(u"QLabel {\n"
"    color: #F0CB76;\n"
"	background-color: transparent;\n"
"}")
        self.label_6.setAlignment(Qt.AlignCenter)
        self.table_stockin = QTableView(self.frame_stockin)
        self.table_stockin.setObjectName(u"table_stockin")
        self.table_stockin.setGeometry(QRect(20, 130, 381, 221))
        sizePolicy.setHeightForWidth(self.table_stockin.sizePolicy().hasHeightForWidth())
        self.table_stockin.setSizePolicy(sizePolicy)
        self.table_stockin.setMinimumSize(QSize(0, 220))
        self.table_stockin.setStyleSheet(u"QTableView {\n"
"    background-color: #222222;\n"
"    color: #E6E6E6;\n"
"    border: 1px solid #3C3C3C;\n"
"    gridline-color: #373737;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #948052;\n"
"    color: #F4F6FC;\n"
"    border: 1px solid #3C3C3C;\n"
"    padding: 8px;\n"
"}")

        self.gridLayout.addWidget(self.frame_stockin, 0, 0, 1, 1)

        self.frame_stockout = QFrame(self.card_frame)
        self.frame_stockout.setObjectName(u"frame_stockout")
        sizePolicy2.setHeightForWidth(self.frame_stockout.sizePolicy().hasHeightForWidth())
        self.frame_stockout.setSizePolicy(sizePolicy2)
        self.frame_stockout.setMinimumSize(QSize(420, 260))
        self.frame_stockout.setStyleSheet(u"QFrame#frame_stockout {\n"
"	 background-color: transparent;\n"
"    border: 1px solid #3C3C3C;\n"
"    border-radius: 15px;\n"
"}\n"
"   ")
        self.frame_stockout.setFrameShape(QFrame.StyledPanel)
        self.frame_stockout.setFrameShadow(QFrame.Raised)
        self.label_8 = QLabel(self.frame_stockout)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(170, 40, 101, 51))
        self.label_8.setFont(font2)
        self.label_8.setStyleSheet(u"QLabel {\n"
"    color: #FFB347;\n"
"	background-color:transparent;\n"
"}")
        self.label_8.setAlignment(Qt.AlignCenter)
        self.label_3 = QLabel(self.frame_stockout)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(160, 10, 114, 37))
        sizePolicy2.setHeightForWidth(self.label_3.sizePolicy().hasHeightForWidth())
        self.label_3.setSizePolicy(sizePolicy2)
        self.label_3.setFont(font3)
        self.label_3.setStyleSheet(u"QLabel {\n"
"    color:  #FFB347;\n"
"	background-color:transparent;\n"
"}")
        self.label_3.setAlignment(Qt.AlignCenter)
        self.table_stockout = QTableView(self.frame_stockout)
        self.table_stockout.setObjectName(u"table_stockout")
        self.table_stockout.setGeometry(QRect(20, 140, 381, 221))
        sizePolicy.setHeightForWidth(self.table_stockout.sizePolicy().hasHeightForWidth())
        self.table_stockout.setSizePolicy(sizePolicy)
        self.table_stockout.setMinimumSize(QSize(0, 220))
        self.table_stockout.setStyleSheet(u"QTableView {\n"
"    background-color: #222222;\n"
"    color: #E6E6E6;\n"
"    border: 1px solid #3C3C3C;\n"
"    gridline-color: #373737;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #948052;\n"
"    color: #F4F6FC;\n"
"    border:  1px solid #3C3C3C;\n"
"    padding: 8px;\n"
"}")

        self.gridLayout.addWidget(self.frame_stockout, 1, 1, 1, 1)


        self.horizontalLayout_3.addLayout(self.gridLayout)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)


        self.horizontalLayout_4.addWidget(self.card_frame)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.scrollArea)


        self.horizontalLayout_2.addLayout(self.verticalLayout)


        self.retranslateUi(ReportPage)

        QMetaObject.connectSlotsByName(ReportPage)
    # setupUi

    def retranslateUi(self, ReportPage):
        ReportPage.setWindowTitle(QCoreApplication.translate("ReportPage", u"Form", None))
        self.combobox_report.setItemText(0, QCoreApplication.translate("ReportPage", u"Weekly Report", None))
        self.combobox_report.setItemText(1, QCoreApplication.translate("ReportPage", u"Monthly Report", None))

        self.export_button.setText(QCoreApplication.translate("ReportPage", u"Export", None))
        self.label_9.setText(QCoreApplication.translate("ReportPage", u"PULL", None))
        self.label_4.setText(QCoreApplication.translate("ReportPage", u"S T O C K", None))
        self.label_2.setText(QCoreApplication.translate("ReportPage", u"C U R R E N T", None))
        self.label_7.setText(QCoreApplication.translate("ReportPage", u"STOCK", None))
        self.label.setText(QCoreApplication.translate("ReportPage", u"S T O C K", None))
        self.label_6.setText(QCoreApplication.translate("ReportPage", u"IN", None))
        self.label_8.setText(QCoreApplication.translate("ReportPage", u"OUT", None))
        self.label_3.setText(QCoreApplication.translate("ReportPage", u"S T O C K", None))
    # retranslateUi

