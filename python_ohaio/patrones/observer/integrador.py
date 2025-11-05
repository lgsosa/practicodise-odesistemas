"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\observer
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 1
"""

# ================================================================================
# ARCHIVO 1/1: observer.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\observer\observer.py
# ================================================================================

class Subject:
    def __init__(self):
        self._obs = []

    def suscribir(self, o):
        self._obs.append(o)

    def notificar(self, dato):
        for o in self._obs:
            o.update(dato)

class Observer:
    def update(self, dato):
        ...


