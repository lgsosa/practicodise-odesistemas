from .OhaioException import OhaioException

class StockInsuficienteException(OhaioException):
    """Se lanza cuando se intenta vender un producto sin stock."""
    pass
