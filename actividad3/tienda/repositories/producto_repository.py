from tienda.models.producto import Producto


class ProductoRepository:
    """Capa de acceso a datos de productos."""

    _productos = [
        Producto(1, "Laptop", 3500.00),
        Producto(2, "Mouse", 45.50),
        Producto(3, "Teclado", 120.00)
    ]

    @classmethod
    def listar_todos(cls):
        return cls._productos

    @classmethod
    def agregar(cls, nombre, precio):
        nuevo_id = cls._generar_id()
        producto = Producto(nuevo_id, nombre, precio)
        cls._productos.append(producto)
        return producto

    @classmethod
    def _generar_id(cls):
        if not cls._productos:
            return 1

        return max(producto.id for producto in cls._productos) + 1