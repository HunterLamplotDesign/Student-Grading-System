# Form implementation generated from reading ui file 'grading.ui'
#
# Created by: PyQt6 UI code generator
# WARNING: Any manual changes made to this file will be lost when pyuic6 is run again.

from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(400, 300)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Student Name
        self.labelName = QtWidgets.QLabel(self.centralwidget)
        self.labelName.setGeometry(QtCore.QRect(30, 30, 120, 25))
        self.labelName.setText("Student Name")

        self.nameInput = QtWidgets.QLineEdit(self.centralwidget)
        self.nameInput.setGeometry(QtCore.QRect(150, 30, 200, 25))
        self.nameInput.setObjectName("nameInput")

        # Attempts
        self.labelAttempts = QtWidgets.QLabel(self.centralwidget)
        self.labelAttempts.setGeometry(QtCore.QRect(30, 70, 120, 25))
        self.labelAttempts.setText("Attempts (1-4)")

        self.attemptsInput = QtWidgets.QLineEdit(self.centralwidget)
        self.attemptsInput.setGeometry(QtCore.QRect(150, 70, 200, 25))
        self.attemptsInput.setObjectName("attemptsInput")

        # Scores
        self.labelScores = QtWidgets.QLabel(self.centralwidget)
        self.labelScores.setGeometry(QtCore.QRect(30, 110, 120, 25))
        self.labelScores.setText("Scores")

        self.scoresInput = QtWidgets.QLineEdit(self.centralwidget)
        self.scoresInput.setGeometry(QtCore.QRect(150, 110, 200, 25))
        self.scoresInput.setObjectName("scoresInput")

        # Submit Button
        self.submitButton = QtWidgets.QPushButton(self.centralwidget)
        self.submitButton.setGeometry(QtCore.QRect(150, 150, 100, 30))
        self.submitButton.setObjectName("submitButton")
        self.submitButton.setText("Submit")

        # Status Label
        self.statusLabel = QtWidgets.QLabel(self.centralwidget)
        self.statusLabel.setGeometry(QtCore.QRect(30, 200, 320, 25))
        self.statusLabel.setObjectName("statusLabel")

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Student Grading System"))
