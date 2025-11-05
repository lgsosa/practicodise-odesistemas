"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\ventas
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: ItemPedido.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\ventas\ItemPedido.py
# ================================================================================

class ItemPedido:
    def __init__(self, producto, cantidad: int = 1):
        self.producto = producto
        self.cantidad = cantidad


# ================================================================================
# ARCHIVO 2/2: Pedido.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\ventas\Pedido.py
# ================================================================================

from typing import List
from .ItemPedido import ItemPedido

class Pedido:
    def __init__(self):
        self.items: List[ItemPedido] = []

    def agregar(self, item: ItemPedido):
        self.items.append(item)


