from flask import Flask, redirect, url_for
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    from tienda.controllers.producto_controller import producto_bp
    app.register_blueprint(producto_bp)

    @app.route("/")
    def inicio():
        return redirect(url_for("productos.listar"))

    return app