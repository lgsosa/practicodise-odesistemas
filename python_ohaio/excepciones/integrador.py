"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\excepciones
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: OhaioException.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\excepciones\OhaioException.py
# ================================================================================

class OhaioException(Exception):
    """Excepción base del sistema OHAIO."""
    pass


# ================================================================================
# ARCHIVO 2/2: StockInsuficienteException.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\excepciones\StockInsuficienteException.py
# ================================================================================

from .OhaioException import OhaioException

class StockInsuficienteException(OhaioException):
    """Se lanza cuando se intenta vender un producto sin stock."""
    pass


