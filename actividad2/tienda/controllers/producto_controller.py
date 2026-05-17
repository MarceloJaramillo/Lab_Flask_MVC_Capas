from flask import Blueprint, render_template, request, redirect, url_for, flash
from tienda.models.producto import Producto

producto_bp = Blueprint("productos", __name__, url_prefix="/productos")


@producto_bp.route("/")
def listar():
    productos = Producto.listar_todos()
    return render_template("productos/lista.html", productos=productos)


@producto_bp.route("/agregar", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        precio = request.form.get("precio", "").strip()

        if not nombre:
            flash("Debe ingresar el nombre del producto.", "error")
            return render_template("productos/formulario.html")

        if not precio:
            flash("Debe ingresar el precio del producto.", "error")
            return render_template("productos/formulario.html")

        try:
            precio_numero = float(precio)

            if precio_numero <= 0:
                flash("El precio debe ser mayor a cero.", "error")
                return render_template("productos/formulario.html")

            Producto.agregar(nombre, precio_numero)
            flash("Producto agregado correctamente.", "ok")
            return redirect(url_for("productos.listar"))

        except ValueError:
            flash("El precio debe ser un número válido.", "error")
            return render_template("productos/formulario.html")

    return render_template("productos/formulario.html")