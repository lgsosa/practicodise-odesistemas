"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: Bebida.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Bebida.py
# ================================================================================

from .Producto import Producto

class Bebida(Producto):
    def tipo(self):
        return "Bebida"


# ================================================================================
# ARCHIVO 2/5: Combo.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Combo.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/5: Hamburguesa.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Hamburguesa.py
# ================================================================================

from .Producto import Producto

class Hamburguesa(Producto):
    def tipo(self):
        return "Hamburguesa"


# ================================================================================
# ARCHIVO 4/5: Papas.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Papas.py
# ================================================================================

from .Producto import Producto

class Papas(Producto):
    def tipo(self):
        return "Papas"


# ================================================================================
# ARCHIVO 5/5: Producto.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Producto.py
# ================================================================================

from abc import ABC, abstractmethod

class Producto(ABC):
    def __init__(self, nombre: str, precio_base: float):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def tipo(self) -> str:
        ...

    def __str__(self):
        return f"{self.tipo()}({self.nombre})"


