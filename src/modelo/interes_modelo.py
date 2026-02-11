class InteresCompuesto:
    def calcular(self, capital, tasa, anios, capitalizacion):
        tasa_decimal = tasa / 100
        monto = capital * (1 + tasa_decimal /
                           capitalizacion) ** (capitalizacion * anios)
        return round(monto, 2)
