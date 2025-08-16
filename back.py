import sys
import time
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMessageBox
from front import Ui_MainWindow


class TCParserBackEnd(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.Update_Button.clicked.connect(self.)
        self.Check_For_Updates_button.clicked.connect(self.)



if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = TCParserBackEnd()
    window.show()
    sys.exit(app.exec_())