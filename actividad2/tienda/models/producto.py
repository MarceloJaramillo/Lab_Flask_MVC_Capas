class Producto:
    """Modelo que representa un producto del catálogo."""

    _productos = [
        {"id": 1, "nombre": "Laptop", "precio": 3500.00},
        {"id": 2, "nombre": "Mouse", "precio": 45.50},
        {"id": 3, "nombre": "Teclado", "precio": 120.00}
    ]

    def __init__(self, id, nombre, precio):
        self.id = id
        self.nombre = nombre
        self.precio = precio

    @classmethod
    def listar_todos(cls):
        return [cls(**producto) for producto in cls._productos]

    @classmethod
    def agregar(cls, nombre, precio):
        nuevo_id = max([producto["id"] for producto in cls._productos], default=0) + 1

        nuevo_producto = {
            "id": nuevo_id,
            "nombre": nombre,
            "precio": precio
        }

        cls._productos.append(nuevo_producto)

        return cls(nuevo_id, nombre, precio)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio
        }