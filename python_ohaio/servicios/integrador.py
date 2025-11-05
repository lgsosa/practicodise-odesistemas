"""
Archivo integrador generado automaticamente
Directorio: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios
Fecha: 2025-11-05 08:53:54
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: mensajes_service.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\mensajes_service.py
# ================================================================================

class MensajesService:
    def info(self, msg: str):
        print(f"[INFO] {msg}")

    def warn(self, msg: str):
        print(f"[WARN] {msg}")

    def error(self, msg: str):
        print(f"[ERROR] {msg}")


# ================================================================================
# ARCHIVO 2/5: menu_service.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\menu_service.py
# ================================================================================

from ..patrones.factory.producto_factory import crear_producto

class MenuService:
    """Crea productos sin repetir lógica (Factory Method)."""
    def __init__(self):
        self.catalogo = []

    def alta_producto(self, tipo, nombre, precio):
        p = crear_producto(tipo, nombre, precio)
        self.catalogo.append(p)
        return p


# ================================================================================
# ARCHIVO 3/5: pedido_service.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\pedido_service.py
# ================================================================================

from ..entidades.ventas.ItemPedido import ItemPedido

class PedidoService:
    def __init__(self, precio_service):
        self.precio_service = precio_service

    def agregar(self, pedido, producto, cantidad=1):
        pedido.agregar(ItemPedido(producto, cantidad))

    def total(self, pedido):
        return sum(self.precio_service.total_item(i) for i in pedido.items)


# ================================================================================
# ARCHIVO 4/5: precio_service.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\precio_service.py
# ================================================================================

from ..patrones.strategy.precio_lista import PrecioLista

class PrecioService:
    """Permite cambiar la estrategia de precios (Strategy)."""
    def __init__(self, strategy=None):
        self.strategy = strategy or PrecioLista()

    def set_strategy(self, s):
        self.strategy = s

    def total_item(self, item):
        return self.strategy.calcular_precio(item.producto, item.producto.precio_base) * item.cantidad


# ================================================================================
# ARCHIVO 5/5: stock_service.py
# Ruta: C:\Users\Luci\OneDrive\Escritorio\Parcial\python_ohaio\servicios\stock_service.py
# ================================================================================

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


