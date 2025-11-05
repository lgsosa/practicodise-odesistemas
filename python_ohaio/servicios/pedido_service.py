from ..entidades.ventas.ItemPedido import ItemPedido

class PedidoService:
    def __init__(self, precio_service):
        self.precio_service = precio_service

    def agregar(self, pedido, producto, cantidad=1):
        pedido.agregar(ItemPedido(producto, cantidad))

    def total(self, pedido):
        return sum(self.precio_service.total_item(i) for i in pedido.items)
