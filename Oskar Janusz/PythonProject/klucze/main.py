import sys

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox, QFileDialog

from layout import Ui_Dialog


class MyForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.checkBtn.clicked.connect(self.checkBtn)
        self.ui.loadBtn.clicked.connect(self.read_button)
        self.show()

    def check(self, key):
        key = key.split("-")
        if len(key) != 3 or len(key[0]) != 4 or len(key[1]) != 4 or len(key[2]) != 4:
            raise Exception("Błędny format klucza")
        try:
            a = int(key[0], base=16)
            b = int(key[1], base=16)
            c = int(key[2], base=16)
        except ValueError:
            raise Exception("Błędny format klutzy!")

        return a - b == c

    def checkBtn(self):
        try:
            result = self.check(self.ui.keyEdit.text())
        except Exception as e:
            msg = QMessageBox()
            msg.setText(e.args[0])
            msg.exec()
            return
        
        if result:
            msg = QMessageBox()
            msg.setText("Klucz prawidłowy")
            msg.exec()
        else:
            msg = QMessageBox()
            msg.setText("Klucz nieprawidłowy")
            msg.exec()

    def read_button(self):
        path, _ = QFileDialog.getOpenFileName(self, "wczytaj plik", ".")
        with open(path,'r') as file:
            text = file.read()
        text = text.split("\n")
        # self.ui.listWidget.addItems(text)
        for line in text:
            self.ui.listWidget.addItem(line)
            try:
                result = self.check(line)
            except Exception as e:
                result = False
            if result:
                self.ui.listWidget.item(self.ui.listWidget.count() - 1).setBackground(QColor("#00FF00"))
            else:
                self.ui.listWidget.item(self.ui.listWidget.count() - 1).setBackground(QColor("#FF0000"))



if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = MyForm()
    app.exec()