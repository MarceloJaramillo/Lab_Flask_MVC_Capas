# Reflexión MVC - Actividad 2

## 1. ¿Qué responsabilidad asume cada uno de los tres componentes del MVC en esta aplicación?

En esta aplicación, el patrón MVC permite separar el código según responsabilidades.

El Modelo está representado por la clase `Producto`, ubicada en `tienda/models/producto.py`. Este componente se encarga de representar los datos del producto y de manejar temporalmente la lista de productos en memoria. También contiene métodos para listar productos y agregar nuevos registros.

La Vista está representada por los archivos HTML dentro de la carpeta `tienda/templates`. Estas plantillas se encargan de mostrar la información al usuario. Por ejemplo, `lista.html` muestra el catálogo de productos y `formulario.html` muestra el formulario para agregar un nuevo producto.

El Controlador está representado por el archivo `producto_controller.py`, ubicado en `tienda/controllers`. Este componente recibe las solicitudes del usuario, llama al modelo cuando necesita datos o cuando debe registrar un producto, y finalmente devuelve la vista correspondiente.

Gracias a esta separación, el código queda más ordenado que en la Actividad 1, donde todo estaba dentro de un solo archivo `app.py`.

## 2. ¿Qué ventajas aporta el uso de Blueprints frente a registrar todas las rutas en app.py?

El uso de Blueprints permite agrupar rutas relacionadas en módulos independientes. En este caso, todas las rutas relacionadas con productos están dentro del Blueprint `producto_bp`.

Esto evita que el archivo `app.py` crezca demasiado y se llene de rutas. Además, permite que la aplicación sea más fácil de mantener, porque cada grupo de rutas puede estar separado por funcionalidad.

Por ejemplo, si más adelante se agregan rutas para clientes, ventas o categorías, se podría crear un Blueprint diferente para cada módulo. Así, el proyecto mantiene una estructura clara y escalable.

Otra ventaja es que el archivo `app.py` queda como punto de entrada de la aplicación, mientras que los controladores se encargan de manejar las rutas específicas.

## 3. ¿Dónde queda mezclado el acceso a datos con la lógica del modelo? ¿Por qué podría ser un problema?

Aunque la Actividad 2 mejora la estructura usando MVC, todavía existe una limitación importante: el acceso a datos sigue mezclado dentro del modelo `Producto`.

La clase `Producto` no solo representa la entidad producto, sino que también almacena la lista `_productos` y contiene métodos para agregar y listar datos. Esto significa que el modelo está cumpliendo más de una responsabilidad.

Esto podría ser un problema si más adelante se desea cambiar el almacenamiento en memoria por una base de datos como SQLite, MySQL o PostgreSQL. En ese caso habría que modificar directamente el modelo, porque ahí se encuentra la lógica de almacenamiento.

Por ese motivo, en una arquitectura más profesional se recomienda separar el acceso a datos en una capa de repositorios y la lógica de negocio en una capa de servicios. Esa mejora se realizará en la Actividad 3.