from PyQt5.QtWidgets import QApplication, QDialog
from vista.interes_vista import Ui_Dialog
from logica.interes_controlador import InteresControlador
import sys


class Ventana(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.controlador = InteresControlador(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec_())
