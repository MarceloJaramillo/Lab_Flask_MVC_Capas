from flask import Blueprint, render_template, request, redirect, url_for, flash
from tienda.services.producto_service import ProductoService
from tienda.exceptions import ProductoInvalidoError

producto_bp = Blueprint("productos", __name__, url_prefix="/productos")


@producto_bp.route("/")
def listar():
    productos = ProductoService.listar_productos()
    return render_template("productos/lista.html", productos=productos)


@producto_bp.route("/agregar", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        nombre = request.form.get("nombre", "")
        precio = request.form.get("precio", "")

        try:
            ProductoService.crear_producto(nombre, precio)
            flash("Producto agregado correctamente.", "ok")
            return redirect(url_for("productos.listar"))

        except ProductoInvalidoError as error:
            flash(str(error), "error")
            return render_template(
                "productos/formulario.html",
                nombre=nombre,
                precio=precio
            )

    return render_template("productos/formulario.html")