"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\stock
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: Stock.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\stock\Stock.py
# ================================================================================

from ...patrones.observer.observer import Subject

class Stock(Subject):
    """Observer: notifica cuando baja el stock."""
    def __init__(self):
        super().__init__()
        self.insumos = {}

    def set_insumo(self, nombre, cantidad):
        self.insumos[nombre] = cantidad

    def consumir(self, nombre, cantidad):
        if nombre not in self.insumos:
            return
        self.insumos[nombre] -= cantidad
        if self.insumos[nombre] <= 5:
            self.notificar((nombre, self.insumos[nombre]))


