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
