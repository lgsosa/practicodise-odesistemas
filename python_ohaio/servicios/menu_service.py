from ..patrones.factory.producto_factory import crear_producto

class MenuService:
    """Crea productos sin repetir lógica (Factory Method)."""
    def __init__(self):
        self.catalogo = []

    def alta_producto(self, tipo, nombre, precio):
        p = crear_producto(tipo, nombre, precio)
        self.catalogo.append(p)
        return p
