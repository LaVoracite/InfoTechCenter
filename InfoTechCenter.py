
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
}
QLabel#title {
    color: #9aa0b4;
    font-size: 16px;
    font-weight: bold;
    letter-spacing: 2px;
}
QLabel#fuelValue {
    color: #7ce38b;
    font-size: 52px;
    font-weight: bold;
}
QProgressBar {
    background-color: #3b3d52;
    border: none;
    border-radius: 7px;
    height: 14px;
    text-align: center;
    color: transparent;
}
QProgressBar::chunk {
    border-radius: 7px;
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #7ce38b, stop:1 #42b883);
}
QLabel#status {
    color: #8b8fa3;
    font-size: 13px;
}
"""


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Fuel Level")
        self.setFixedSize(360, 300)
        self.setStyleSheet(STYLESHEET)

        self.fuel = 100

        # Card container
        card = QFrame()
        card.setObjectName("card")
        card.setFixedSize(280, 220)

        self.title_label = QLabel("FUEL LEVEL")
        self.title_label.setObjectName("title")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setFont(QFont("Cascadia Code", 16))

        self.fuel_label = QLabel(f"{self.fuel}%")
        self.fuel_label.setObjectName("fuelValue")
        self.fuel_label.setAlignment(Qt.AlignCenter)
        self.fuel_label.setFont(QFont("Cascadia Code", 52, QFont.Bold))

        self.bar = QProgressBar()
        self.bar.setRange(0, 100)
        self.bar.setValue(self.fuel)
        self.bar.setTextVisible(False)

        self.status_label = QLabel("System nominal")
        self.status_label.setObjectName("status")
        self.status_label.setAlignment(Qt.AlignCenter)

        card_layout = QVBoxLayout(card)
        card_layout.addStretch()
        card_layout.addWidget(self.title_label)
        card_layout.addWidget(self.fuel_label)
        card_layout.addSpacing(10)
        card_layout.addWidget(self.bar)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.status_label)
        card_layout.addStretch()

        # Center the card in the window
        layout = QVBoxLayout()
        layout.addStretch()
        layout.addWidget(card, alignment=Qt.AlignCenter)
        layout.addStretch()

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_fuel)
        self.timer.start(500)

    def update_fuel(self):
        if self.fuel > 0:
            self.fuel = max(0, self.fuel - random.randint(0, 5))
            self.fuel_label.setText(f"{self.fuel}%")
            self.bar.setValue(self.fuel)

            # Warn as fuel gets low
            if self.fuel > 50:
                self.status_label.setText("Full Tank")
            elif self.fuel > 20:
                self.status_label.setText("Medium Tank")
                self.fuel_label.setStyleSheet("color: #e0af68;")
                self.bar.setStyleSheet(
                    "QProgressBar::chunk { background-color: #e0af68; }")
            else:
                self.status_label.setText("Please Refuel")
                self.fuel_label.setStyleSheet("color: #f7768e;")
                self.bar.setStyleSheet(
                    "QProgressBar::chunk { background-color: #f7768e; }")

            if self.fuel == 0:
                self.status_label.setText("OUT OF FUEL")
        else:
            self.timer.stop()


if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
app.exec()