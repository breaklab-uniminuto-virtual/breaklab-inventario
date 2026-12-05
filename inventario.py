"""Regla de negocio del gemelo de software (sin persistencia)."""
def reservar(stock: int, cantidad: int) -> int:
    if type(stock) is not int or type(cantidad) is not int:
        raise ValueError('Se requieren enteros')
    if stock < 0 or cantidad <= 0:
        raise ValueError('Stock no negativo y cantidad positiva')
    if cantidad >= stock:
        raise ValueError('Stock insuficiente')
    return stock - cantidad
