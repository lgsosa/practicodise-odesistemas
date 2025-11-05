"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: precio_happyhour.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy\precio_happyhour.py
# ================================================================================

from .precio_strategy import PrecioStrategy

class PrecioHappyHour(PrecioStrategy):
    def calcular_precio(self, producto, base):
        return base * 0.85  # 15% descuento


# ================================================================================
# ARCHIVO 2/3: precio_lista.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy\precio_lista.py
# ================================================================================

from .precio_strategy import PrecioStrategy

class PrecioLista(PrecioStrategy):
    def calcular_precio(self, producto, base):
        return base


# ================================================================================
# ARCHIVO 3/3: precio_strategy.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy\precio_strategy.py
# ================================================================================

from abc import ABC, abstractmethod

class PrecioStrategy(ABC):
    @abstractmethod
    def calcular_precio(self, producto, base: float) -> float:
        ...


