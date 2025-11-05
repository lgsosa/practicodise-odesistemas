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
