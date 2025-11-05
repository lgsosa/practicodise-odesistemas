from abc import ABC, abstractmethod

class PrecioStrategy(ABC):
    @abstractmethod
    def calcular_precio(self, producto, base: float) -> float:
        ...
