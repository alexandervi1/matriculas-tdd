class CalculadoraMatricula:
    VALOR_BASE = 500

    def calcular(self, promedio):
        if not 0 <= promedio <= 10:
            raise ValueError("El promedio debe estar entre 0 y 10")

        descuento = self.obtener_descuento(promedio)
        return self.VALOR_BASE * (1 - descuento)

    def obtener_descuento(self, promedio):
        if promedio >= 9:
            return 0.15
        
        if promedio >= 8:
            return 0.10
        return 0
