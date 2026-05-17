# Análisis crítico - Actividad 1

## 1. ¿Qué responsabilidades distintas conviven en el archivo app.py?

En el archivo `app.py` conviven varias responsabilidades diferentes. Por un lado, se encuentra la configuración de la aplicación Flask. También se definen las rutas que reciben las peticiones del usuario, como el inicio, el listado de productos y el formulario para agregar productos.

Además, el mismo archivo contiene los datos de productos almacenados en una lista en memoria. También incluye la lógica para agregar nuevos productos, validar datos básicos y redirigir al usuario después del registro.

Finalmente, el archivo contiene el HTML y el CSS usados para mostrar las pantallas. Esto significa que en un solo archivo están mezcladas la presentación, la lógica de negocio, el almacenamiento de datos y el control de rutas.

## 2. ¿Qué problemas podría enfrentar un equipo de cinco personas trabajando sobre este código?

Un equipo de cinco personas podría tener varios problemas trabajando sobre este código. Como todo está en un solo archivo, varios integrantes tendrían que modificar el mismo `app.py` al mismo tiempo, lo que puede generar conflictos al usar Git.

También sería difícil dividir responsabilidades. Por ejemplo, una persona que quiere mejorar el diseño tendría que entrar al mismo archivo donde otra persona está modificando la lógica de productos. Esto aumenta el riesgo de errores.

Además, cuando la aplicación crezca, el archivo se volverá más largo y difícil de entender. Esto afectaría el mantenimiento, la lectura del código y la posibilidad de agregar nuevas funcionalidades.

## 3. ¿Qué ocurre si se desea cambiar el almacenamiento de una lista en memoria a una base de datos?

Si se desea cambiar el almacenamiento de una lista en memoria a una base de datos, habría que modificar directamente el archivo `app.py`.

Esto ocurre porque la lógica de almacenamiento está mezclada con las rutas y la presentación. Por ejemplo, la función que lista productos usa directamente la lista `productos`, y la función que agrega productos también modifica esa misma lista.

Si se usara una base de datos, habría que cambiar las funciones para abrir conexiones, ejecutar consultas SQL, insertar registros y consultar productos. Esto haría que el archivo `app.py` crezca aún más y se vuelva más difícil de mantener.

## 4. ¿Cómo se realizarían pruebas unitarias sobre la lógica de productos sin levantar el servidor?

En esta versión sería complicado realizar pruebas unitarias sin levantar el servidor, porque la lógica de productos está dentro de las rutas Flask.

Para probar correctamente la lógica, sería mejor separar la lógica de productos en funciones, clases o servicios independientes. De esa manera se podría probar, por ejemplo, la creación o validación de productos sin necesidad de ejecutar toda la aplicación web.

En la estructura actual, las pruebas estarían muy acopladas a Flask y a las peticiones HTTP. Esto demuestra una de las principales limitaciones de tener toda la aplicación en un solo archivo.