import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from view.PromoView import PromoView
from controller.PromoController import PromoController

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cashync - Promo Module")
        self.resize(1000, 650)
        self.setStyleSheet("background-color: #F4F4F5;") # Global bg

        self.view = PromoView()
        self.controller = PromoController(self.view)
        self.setCentralWidget(self.view)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())