from tienda.repositories.producto_repository import ProductoRepository
from tienda.exceptions import ProductoInvalidoError


class ProductoService:
    """Capa de reglas de negocio de productos."""

    @staticmethod
    def listar_productos():
        return ProductoRepository.listar_todos()

    @staticmethod
    def crear_producto(nombre, precio):
        nombre = nombre.strip() if nombre else ""
        precio = precio.strip() if precio else ""

        if not nombre:
            raise ProductoInvalidoError("El nombre del producto es obligatorio.")

        if len(nombre) < 2:
            raise ProductoInvalidoError("El nombre debe tener al menos 2 caracteres.")

        if not precio:
            raise ProductoInvalidoError("El precio del producto es obligatorio.")

        try:
            precio_numero = float(precio)
        except ValueError:
            raise ProductoInvalidoError("El precio debe ser un número válido.")

        if precio_numero <= 0:
            raise ProductoInvalidoError("El precio debe ser mayor a cero.")

        return ProductoRepository.agregar(nombre, precio_numero)