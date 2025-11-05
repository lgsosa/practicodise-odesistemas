from typing import List
from .ItemPedido import ItemPedido

class Pedido:
    def __init__(self):
        self.items: List[ItemPedido] = []

    def agregar(self, item: ItemPedido):
        self.items.append(item)
