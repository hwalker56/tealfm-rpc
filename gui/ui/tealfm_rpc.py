# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tealfm-rpccuaHUa.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QLabel, QLayout, QMainWindow,
    QPlainTextEdit, QPushButton, QSizePolicy, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(300, 175)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(300, 175))
        MainWindow.setMaximumSize(QSize(300, 175))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutWidget = QWidget(self.centralwidget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(20, 10, 258, 156))
        self.verticalLayout = QVBoxLayout(self.layoutWidget)
#ifndef Q_OS_MACOS
        self.verticalLayout.setSpacing(-1)
#endif
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.handleLabel = QLabel(self.layoutWidget)
        self.handleLabel.setObjectName(u"handleLabel")
        self.handleLabel.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout.addWidget(self.handleLabel)

        self.handleEntry = QPlainTextEdit(self.layoutWidget)
        self.handleEntry.setObjectName(u"handleEntry")
        self.handleEntry.setMinimumSize(QSize(0, 30))
        self.handleEntry.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout.addWidget(self.handleEntry)

        self.intervalLabel = QLabel(self.layoutWidget)
        self.intervalLabel.setObjectName(u"intervalLabel")
        self.intervalLabel.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout.addWidget(self.intervalLabel)

        self.intervalEntry = QSpinBox(self.layoutWidget)
        self.intervalEntry.setObjectName(u"intervalEntry")
        self.intervalEntry.setMinimumSize(QSize(0, 25))
        self.intervalEntry.setMaximumSize(QSize(16777215, 16777215))
        self.intervalEntry.setMinimum(5)
        self.intervalEntry.setMaximum(99999)

        self.verticalLayout.addWidget(self.intervalEntry)

        self.saveButton = QPushButton(self.layoutWidget)
        self.saveButton.setObjectName(u"saveButton")
        self.saveButton.setMaximumSize(QSize(16777215, 16777215))

        self.verticalLayout.addWidget(self.saveButton)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"tealfm-rpc - Settings", None))
        self.handleLabel.setText(QCoreApplication.translate("MainWindow", u"ATProto handle:", None))
        self.handleEntry.setPlainText("")
        self.handleEntry.setPlaceholderText(QCoreApplication.translate("MainWindow", u"alice.bsky.social", None))
        self.intervalLabel.setText(QCoreApplication.translate("MainWindow", u"Refresh interval (seconds):", None))
        self.saveButton.setText(QCoreApplication.translate("MainWindow", u"Save", None))
    # retranslateUi

