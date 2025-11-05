from .precio_strategy import PrecioStrategy

class PrecioLista(PrecioStrategy):
    def calcular_precio(self, producto, base):
        return base
