from ..excepciones.StockInsuficienteException import StockInsuficienteException

class StockService:
    """Valida y descuenta insumos, notifica si hay poco stock."""
    def __init__(self, stock, umbral=5):
        self.stock = stock
        self.umbral = umbral

    def consumir(self, nombre, cantidad):
        if self.stock.insumos.get(nombre, 0) < cantidad:
            raise StockInsuficienteException(f"Stock insuficiente de {nombre}")
        self.stock.consumir(nombre, cantidad)
