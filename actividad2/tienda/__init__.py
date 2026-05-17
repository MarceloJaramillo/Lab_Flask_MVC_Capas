from flask import Flask, redirect, url_for


def create_app():
    app = Flask(__name__)
    app.secret_key = "clave_secreta_actividad2_mvc"

    from tienda.controllers.producto_controller import producto_bp
    app.register_blueprint(producto_bp)

    @app.route("/")
    def inicio():
        return redirect(url_for("productos.listar"))

    return app