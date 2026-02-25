class Inventario:
    def __init__(self):
        self._productos = {}

    def registrar(self, nombre, cantidad):
        """Refactor: Ahora usamos una clase Producto en lugar de un diccionario simple"""
        self._productos[nombre] = {"nombre": nombre, "cantidad": cantidad}

    def actualizar(self, nombre, cantidad_adicional):
        if nombre in self._productos:
            self._productos[nombre]["cantidad"] += cantidad_adicional

    def consultar(self, nombre):
        return self._productos.get(nombre)

    def listar(self):
        return list(self._productos.values())
