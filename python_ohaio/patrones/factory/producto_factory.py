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
