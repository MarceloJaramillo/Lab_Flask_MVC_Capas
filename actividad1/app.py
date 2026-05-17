from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Datos en memoria.
# En esta primera actividad todo vive en el mismo archivo:
# rutas, datos, lógica y HTML.
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 3500.00},
    {"id": 2, "nombre": "Mouse", "precio": 45.50},
    {"id": 3, "nombre": "Teclado", "precio": 120.00}
]


plantilla_base = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{{ titulo }}</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            background: #f3f6fb;
            color: #1f2937;
        }

        .navbar {
            background: #111827;
            color: white;
            padding: 18px 40px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .navbar h1 {
            margin: 0;
            font-size: 22px;
        }

        .navbar a {
            color: white;
            text-decoration: none;
            margin-left: 18px;
            font-weight: bold;
        }

        .container {
            width: 90%;
            max-width: 1000px;
            margin: 40px auto;
        }

        .card {
            background: white;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
        }

        .hero {
            display: flex;
            justify-content: space-between;
            gap: 20px;
            align-items: center;
        }

        .hero h2 {
            font-size: 32px;
            margin: 0 0 10px;
        }

        .hero p {
            color: #6b7280;
            font-size: 16px;
        }

        .btn {
            display: inline-block;
            background: #2563eb;
            color: white;
            padding: 12px 18px;
            border-radius: 10px;
            text-decoration: none;
            border: none;
            cursor: pointer;
            font-weight: bold;
        }

        .btn-success {
            background: #16a34a;
        }

        .btn-secondary {
            background: #64748b;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 22px;
            background: white;
            border-radius: 14px;
            overflow: hidden;
        }

        th {
            background: #111827;
            color: white;
            text-align: left;
            padding: 14px;
        }

        td {
            padding: 14px;
            border-bottom: 1px solid #e5e7eb;
        }

        tr:hover {
            background: #f9fafb;
        }

        .form-group {
            margin-bottom: 18px;
        }

        label {
            display: block;
            font-weight: bold;
            margin-bottom: 8px;
        }

        input {
            width: 100%;
            padding: 12px;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            font-size: 15px;
        }

        .actions {
            margin-top: 20px;
            display: flex;
            gap: 12px;
        }

        .mensaje-error {
            background: #fee2e2;
            color: #991b1b;
            padding: 12px;
            border-radius: 10px;
            margin-bottom: 18px;
            font-weight: bold;
        }
    </style>
</head>
<body>

    <div class="navbar">
        <h1>Tienda Flask</h1>
        <div>
            <a href="/">Inicio</a>
            <a href="/productos">Productos</a>
            <a href="/productos/agregar">Agregar producto</a>
        </div>
    </div>

    <div class="container">
        {{ contenido|safe }}
    </div>

</body>
</html>
"""


@app.route("/")
def inicio():
    contenido = """
    <div class="card hero">
        <div>
            <h2>Bienvenido a la Tienda Flask</h2>
            <p>
                Esta es la primera versión de la aplicación. 
                En esta actividad todo está construido en un solo archivo:
                rutas, datos, lógica y presentación.
            </p>
            <a href="/productos" class="btn">Ver productos</a>
        </div>
        <div>
            <h2>🛒</h2>
        </div>
    </div>
    """

    return render_template_string(
        plantilla_base,
        titulo="Inicio",
        contenido=contenido
    )


@app.route("/productos")
def listar_productos():
    filas = ""

    for producto in productos:
        filas += f"""
        <tr>
            <td>{producto["id"]}</td>
            <td>{producto["nombre"]}</td>
            <td>S/ {producto["precio"]:.2f}</td>
        </tr>
        """

    contenido = f"""
    <div class="card">
        <h2>Listado de Productos</h2>
        <p>Estos productos están almacenados temporalmente en una lista en memoria.</p>

        <a href="/productos/agregar" class="btn btn-success">Agregar producto</a>

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Nombre</th>
                    <th>Precio</th>
                </tr>
            </thead>
            <tbody>
                {filas}
            </tbody>
        </table>
    </div>
    """

    return render_template_string(
        plantilla_base,
        titulo="Productos",
        contenido=contenido
    )


@app.route("/productos/agregar", methods=["GET", "POST"])
def agregar_producto():
    error = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        precio = request.form.get("precio", "").strip()

        if not nombre:
            error = "Debe ingresar el nombre del producto."
        elif not precio:
            error = "Debe ingresar el precio del producto."
        else:
            try:
                precio_numero = float(precio)

                nuevo_producto = {
                    "id": len(productos) + 1,
                    "nombre": nombre,
                    "precio": precio_numero
                }

                productos.append(nuevo_producto)

                return redirect(url_for("listar_productos"))

            except ValueError:
                error = "El precio debe ser un número válido."

    mensaje_error = ""

    if error:
        mensaje_error = f"""
        <div class="mensaje-error">
            {error}
        </div>
        """

    contenido = f"""
    <div class="card">
        <h2>Agregar Producto</h2>
        <p>Completa el formulario para registrar un nuevo producto.</p>

        {mensaje_error}

        <form method="POST">
            <div class="form-group">
                <label>Nombre del producto</label>
                <input type="text" name="nombre" placeholder="Ejemplo: Monitor">
            </div>

            <div class="form-group">
                <label>Precio</label>
                <input type="number" step="0.01" name="precio" placeholder="Ejemplo: 250.00">
            </div>

            <div class="actions">
                <button type="submit" class="btn btn-success">Guardar producto</button>
                <a href="/productos" class="btn btn-secondary">Cancelar</a>
            </div>
        </form>
    </div>
    """

    return render_template_string(
        plantilla_base,
        titulo="Agregar producto",
        contenido=contenido
    )


if __name__ == "__main__":
    app.run(debug=True)