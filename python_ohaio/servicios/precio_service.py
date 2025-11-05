from ..patrones.strategy.precio_lista import PrecioLista

class PrecioService:
    """Permite cambiar la estrategia de precios (Strategy)."""
    def __init__(self, strategy=None):
        self.strategy = strategy or PrecioLista()

    def set_strategy(self, s):
        self.strategy = s

    def total_item(self, item):
        return self.strategy.calcular_precio(item.producto, item.producto.precio_base) * item.cantidad
