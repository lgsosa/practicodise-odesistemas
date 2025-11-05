from typing import List
from .Producto import Producto

class Combo(Producto):
    """Composite: un combo puede contener varios productos."""
    def __init__(self, nombre: str):
        super().__init__(nombre, 0.0)
        self.items: List[Producto] = []

    def agregar(self, producto: Producto):
        self.items.append(producto)

    def tipo(self):
        return "Combo"

    def calcular_precio(self):
        return sum(p.precio_base for p in self.items) * 0.9  # 10% descuento
