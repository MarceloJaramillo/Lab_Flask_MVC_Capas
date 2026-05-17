# Conclusiones - Actividad 3

## 1. ¿Qué mejora introduce separar la capa de servicios?

La separación de la capa de servicios permite organizar mejor las reglas de negocio de la aplicación. En las actividades anteriores, las validaciones y parte de la lógica estaban mezcladas dentro del controlador o del modelo.

En esta tercera actividad, la clase `ProductoService` se encarga de validar los datos antes de crear un producto. Por ejemplo, valida que el nombre no esté vacío, que tenga al menos dos caracteres, que el precio sea numérico y que sea mayor a cero.

Esto mejora la mantenibilidad del código, porque si más adelante cambian las reglas de negocio, solo sería necesario modificar la capa de servicios y no las rutas de Flask ni la capa de almacenamiento.

## 2. ¿Por qué conviene aislar el acceso a datos en repositorios?

Aislar el acceso a datos en repositorios permite separar la forma en que se almacena la información del resto de la aplicación.

En esta actividad, `ProductoRepository` trabaja con una lista en memoria. Sin embargo, si en el futuro se desea usar SQLite, MySQL, PostgreSQL o incluso un archivo JSON, el cambio se realizaría principalmente dentro del repositorio.

Esto evita tener que modificar el controlador o el servicio. Por lo tanto, la aplicación queda más flexible, ordenada y preparada para crecer.

## 3. ¿Qué partes de la aplicación se modificarían si mañana se usa una base de datos real?

Si mañana se cambia el almacenamiento en memoria por una base de datos real, principalmente se modificaría la capa de repositorios.

El archivo `producto_repository.py` tendría que reemplazar la lista en memoria por consultas a una base de datos. Por ejemplo, se podrían implementar consultas SQL para listar productos e insertar nuevos registros.

La capa de servicios podría mantenerse casi igual, porque las reglas de validación no dependen del tipo de almacenamiento. El controlador tampoco tendría que cambiar mucho, porque seguiría llamando a `ProductoService`.

Esto demuestra la ventaja de la arquitectura en capas: cada capa cumple una responsabilidad específica.

## 4. ¿Cómo facilita esta arquitectura el trabajo colaborativo?

La arquitectura en capas facilita el trabajo colaborativo porque cada integrante de un equipo puede trabajar sobre una parte diferente del sistema.

Por ejemplo, una persona puede trabajar en las vistas HTML, otra en los controladores, otra en la lógica de negocio dentro de los servicios y otra en el acceso a datos dentro de los repositorios.

Esto reduce conflictos en Git, mejora la organización del proyecto y permite que el sistema sea más fácil de mantener.

## 5. Comparación con la Actividad 1 y Actividad 2

En la Actividad 1, toda la aplicación estaba concentrada en un único archivo `app.py`. Esto funcionaba para un ejemplo pequeño, pero mezclaba rutas, datos, lógica y presentación.

En la Actividad 2, se aplicó el patrón MVC. Esto permitió separar el modelo, la vista y el controlador. La aplicación quedó más ordenada, pero todavía el modelo mantenía responsabilidades relacionadas con el almacenamiento.

En la Actividad 3, se aplicó una arquitectura en capas. Ahora el controlador, el servicio, el repositorio y el modelo tienen responsabilidades más claras. Esta estructura es más escalable y adecuada para proyectos más grandes.

## 6. Conclusión final

La arquitectura en capas permite construir aplicaciones web más ordenadas, mantenibles y escalables.

Separar controladores, servicios, repositorios y modelos ayuda a reducir el acoplamiento entre componentes. Además, facilita realizar cambios futuros, como migrar de una lista en memoria a una base de datos real.

Esta actividad permitió comprender la importancia de no concentrar toda la lógica en un solo archivo y de organizar el proyecto según responsabilidades.