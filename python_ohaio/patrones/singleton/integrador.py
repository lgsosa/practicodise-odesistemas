"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\singleton
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: config.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\singleton\config.py
# ================================================================================

class _Config:
    def __init__(self):
        self.iva = 0.21
        self.numero_ticket = 1

class Config:
    _inst = None

    def __new__(cls):
        if cls._inst is None:
            cls._inst = _Config()
        return cls._inst


