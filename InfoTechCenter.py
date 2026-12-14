# This will being laying out the intro

#possible window?
import tkinter as tk
import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QVBoxLayout, QProgressBar, QFrame)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont


STYLESHEET = """
QMainWindow {
    background-color: #9ec1a3;
}
QFrame#card {
    background-color: #38332c;
    border-radius: 14px;
    border: 1px solid #3b3d52;
}"""


class StartingWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TestObject")
        self.setStyleSheet(STYLESHEET)
        self.setFixedSize(720, 600)

        card = QWidget()
        card.setObjectName("Base")
        card.setFixedSize(560, 440)

        welcome = QLabel()
        welcome.setText("Welcome and enjoy the ride.")

        card_layout = QVBoxLayout(welcome)
        card_layout.addStretch()
        card_layout.addStretch()

        layout = QVBoxLayout()
        layout.addStretch
        layout.addWidget(card, alignment=Qt.AlignCenter)
        layout.addStretch()
        self.setCentralWidget(welcome)
        

        
app = QApplication([])
window = StartingWindow()
window.show()
app.exec()
