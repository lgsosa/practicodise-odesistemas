"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\factory
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: producto_factory.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\factory\producto_factory.py
# ================================================================================

from ...entidades.productos.Hamburguesa import Hamburguesa
from ...entidades.productos.Papas import Papas
from ...entidades.productos.Bebida import Bebida
from ...entidades.productos.Combo import Combo

def crear_producto(tipo: str, nombre: str, precio: float):
    t = tipo.lower()
    if t == "hamburguesa": return Hamburguesa(nombre, precio)
    if t == "papas": return Papas(nombre, precio)
    if t == "bebida": return Bebida(nombre, precio)
    if t == "combo": return Combo(nombre)
    raise ValueError(f"Tipo desconocido: {tipo}")


