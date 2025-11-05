"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio
Fecha de generacion: 2025-11-05 08:53:54
Total de archivos integrados: 23
Total de directorios procesados: 10
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#
# DIRECTORIO: entidades\productos
#   3. Bebida.py
#   4. Combo.py
#   5. Hamburguesa.py
#   6. Papas.py
#   7. Producto.py
#
# DIRECTORIO: entidades\stock
#   8. Stock.py
#
# DIRECTORIO: entidades\ventas
#   9. ItemPedido.py
#   10. Pedido.py
#
# DIRECTORIO: excepciones
#   11. OhaioException.py
#   12. StockInsuficienteException.py
#
# DIRECTORIO: patrones\factory
#   13. producto_factory.py
#
# DIRECTORIO: patrones\observer
#   14. observer.py
#
# DIRECTORIO: patrones\singleton
#   15. config.py
#
# DIRECTORIO: patrones\strategy
#   16. precio_happyhour.py
#   17. precio_lista.py
#   18. precio_strategy.py
#
# DIRECTORIO: servicios
#   19. mensajes_service.py
#   20. menu_service.py
#   21. pedido_service.py
#   22. precio_service.py
#   23. stock_service.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/23: __init__.py
# Directorio: .
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 2/23: constantes.py
# Directorio: .
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\constantes.py
# ==============================================================================

IVA=0.21
UMBRAL_STOCK=5
HAPPY_HOUR=(18,20)



################################################################################
# DIRECTORIO: entidades\productos
################################################################################

# ==============================================================================
# ARCHIVO 3/23: Bebida.py
# Directorio: entidades\productos
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Bebida.py
# ==============================================================================

from .Producto import Producto

class Bebida(Producto):
    def tipo(self):
        return "Bebida"


# ==============================================================================
# ARCHIVO 4/23: Combo.py
# Directorio: entidades\productos
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Combo.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 5/23: Hamburguesa.py
# Directorio: entidades\productos
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Hamburguesa.py
# ==============================================================================

from .Producto import Producto

class Hamburguesa(Producto):
    def tipo(self):
        return "Hamburguesa"


# ==============================================================================
# ARCHIVO 6/23: Papas.py
# Directorio: entidades\productos
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Papas.py
# ==============================================================================

from .Producto import Producto

class Papas(Producto):
    def tipo(self):
        return "Papas"


# ==============================================================================
# ARCHIVO 7/23: Producto.py
# Directorio: entidades\productos
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\productos\Producto.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: entidades\stock
################################################################################

# ==============================================================================
# ARCHIVO 8/23: Stock.py
# Directorio: entidades\stock
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\stock\Stock.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: entidades\ventas
################################################################################

# ==============================================================================
# ARCHIVO 9/23: ItemPedido.py
# Directorio: entidades\ventas
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\ventas\ItemPedido.py
# ==============================================================================

class ItemPedido:
    def __init__(self, producto, cantidad: int = 1):
        self.producto = producto
        self.cantidad = cantidad


# ==============================================================================
# ARCHIVO 10/23: Pedido.py
# Directorio: entidades\ventas
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\entidades\ventas\Pedido.py
# ==============================================================================

from typing import List
from .ItemPedido import ItemPedido

class Pedido:
    def __init__(self):
        self.items: List[ItemPedido] = []

    def agregar(self, item: ItemPedido):
        self.items.append(item)



################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 11/23: OhaioException.py
# Directorio: excepciones
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\excepciones\OhaioException.py
# ==============================================================================

class OhaioException(Exception):
    """Excepción base del sistema OHAIO."""
    pass


# ==============================================================================
# ARCHIVO 12/23: StockInsuficienteException.py
# Directorio: excepciones
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\excepciones\StockInsuficienteException.py
# ==============================================================================

from .OhaioException import OhaioException

class StockInsuficienteException(OhaioException):
    """Se lanza cuando se intenta vender un producto sin stock."""
    pass



################################################################################
# DIRECTORIO: patrones\factory
################################################################################

# ==============================================================================
# ARCHIVO 13/23: producto_factory.py
# Directorio: patrones\factory
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\factory\producto_factory.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: patrones\observer
################################################################################

# ==============================================================================
# ARCHIVO 14/23: observer.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\observer\observer.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: patrones\singleton
################################################################################

# ==============================================================================
# ARCHIVO 15/23: config.py
# Directorio: patrones\singleton
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\singleton\config.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: patrones\strategy
################################################################################

# ==============================================================================
# ARCHIVO 16/23: precio_happyhour.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy\precio_happyhour.py
# ==============================================================================

from .precio_strategy import PrecioStrategy

class PrecioHappyHour(PrecioStrategy):
    def calcular_precio(self, producto, base):
        return base * 0.85  # 15% descuento


# ==============================================================================
# ARCHIVO 17/23: precio_lista.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy\precio_lista.py
# ==============================================================================

from .precio_strategy import PrecioStrategy

class PrecioLista(PrecioStrategy):
    def calcular_precio(self, producto, base):
        return base


# ==============================================================================
# ARCHIVO 18/23: precio_strategy.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\patrones\strategy\precio_strategy.py
# ==============================================================================

from abc import ABC, abstractmethod

class PrecioStrategy(ABC):
    @abstractmethod
    def calcular_precio(self, producto, base: float) -> float:
        ...



################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 19/23: mensajes_service.py
# Directorio: servicios
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\mensajes_service.py
# ==============================================================================

class MensajesService:
    def info(self, msg: str):
        print(f"[INFO] {msg}")

    def warn(self, msg: str):
        print(f"[WARN] {msg}")

    def error(self, msg: str):
        print(f"[ERROR] {msg}")


# ==============================================================================
# ARCHIVO 20/23: menu_service.py
# Directorio: servicios
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\menu_service.py
# ==============================================================================

from ..patrones.factory.producto_factory import crear_producto

class MenuService:
    """Crea productos sin repetir lógica (Factory Method)."""
    def __init__(self):
        self.catalogo = []

    def alta_producto(self, tipo, nombre, precio):
        p = crear_producto(tipo, nombre, precio)
        self.catalogo.append(p)
        return p


# ==============================================================================
# ARCHIVO 21/23: pedido_service.py
# Directorio: servicios
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\pedido_service.py
# ==============================================================================

from ..entidades.ventas.ItemPedido import ItemPedido

class PedidoService:
    def __init__(self, precio_service):
        self.precio_service = precio_service

    def agregar(self, pedido, producto, cantidad=1):
        pedido.agregar(ItemPedido(producto, cantidad))

    def total(self, pedido):
        return sum(self.precio_service.total_item(i) for i in pedido.items)


# ==============================================================================
# ARCHIVO 22/23: precio_service.py
# Directorio: servicios
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\precio_service.py
# ==============================================================================

from ..patrones.strategy.precio_lista import PrecioLista

class PrecioService:
    """Permite cambiar la estrategia de precios (Strategy)."""
    def __init__(self, strategy=None):
        self.strategy = strategy or PrecioLista()

    def set_strategy(self, s):
        self.strategy = s

    def total_item(self, item):
        return self.strategy.calcular_precio(item.producto, item.producto.precio_base) * item.cantidad


# ==============================================================================
# ARCHIVO 23/23: stock_service.py
# Directorio: servicios
# Ruta completa: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\stock_service.py
# ==============================================================================

from ..excepciones.StockInsuficienteException import StockInsuficienteException

class StockService:
    """Valida y descuenta insumos, notifica si hay poco stock."""
    def __init__(self, stock, umbral=5):
        self.stock = stock
        self.umbral = umbral

    def consumir(self, nombre, cantidad):
        if self.stock.insumos.get(nombre, 0) < cantidad:
            raise StockInsuficienteException(f"Stock insuficiente de {nombre}")
        self.stock.consumir(nombre, cantidad)



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 23
# Generado: 2025-11-05 08:53:54
################################################################################

################################################################################
# main integrado manualmente: .
################################################################################
from python_ohaio.servicios.menu_service import MenuService
from python_ohaio.servicios.pedido_service import PedidoService
from python_ohaio.servicios.precio_service import PrecioService
from python_ohaio.patrones.strategy.precio_happyhour import PrecioHappyHour
from python_ohaio.entidades.ventas.Pedido import Pedido
from python_ohaio.servicios.mensajes_service import MensajesService

def main():
    msg = MensajesService()
    menu = MenuService()

    burger = menu.alta_producto("hamburguesa", "Doble Ohaio", 8500)
    papas = menu.alta_producto("papas", "Papas clásicas", 2800)
    bebida = menu.alta_producto("bebida", "Limonada", 2200)

    precio = PrecioService()
    pedido = Pedido()
    ps = PedidoService(precio)
    ps.agregar(pedido, burger, 1)
    ps.agregar(pedido, papas, 1)
    ps.agregar(pedido, bebida, 1)

    msg.info(f"Total lista: ${ps.total(pedido)}")

    precio.set_strategy(PrecioHappyHour())
    msg.info(f"Total happy-hour: ${ps.total(pedido)}")

if __name__ == "__main__":
    main()
