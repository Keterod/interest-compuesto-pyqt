from modelo.interes_modelo import InteresCompuesto


class InteresControlador:
    def __init__(self, vista):
        self.vista = vista
        self.modelo = InteresCompuesto()
        self.vista.btnCalcular.clicked.connect(self.calcular)

    def calcular(self):
        try:
            capital = float(self.vista.txtCapital.text())
            tasa = float(self.vista.txtTasa.text())
            anios = float(self.vista.txtAnios.text())
            capitalizacion = int(self.vista.txtCapitalizacion.text())

            resultado = self.modelo.calcular(
                capital, tasa, anios, capitalizacion
            )

            self.vista.lblResultado.setText(
                f"Monto final: {resultado}"
            )

        except ValueError:
            self.vista.lblResultado.setText(
                "Error: ingrese solo números"
            )
