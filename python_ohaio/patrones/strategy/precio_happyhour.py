from .precio_strategy import PrecioStrategy

class PrecioHappyHour(PrecioStrategy):
    def calcular_precio(self, producto, base):
        return base * 0.85  # 15% descuento
