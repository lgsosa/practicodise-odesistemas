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
