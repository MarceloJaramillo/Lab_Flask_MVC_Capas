# Laboratorio Flask - MVC y Arquitectura en Capas

Este proyecto corresponde al laboratorio de Flask enfocado en comprender la evolución de una aplicación web desde una estructura básica hasta una arquitectura organizada utilizando el patrón MVC y arquitectura en capas.

La aplicación desarrollada permite gestionar productos mediante una interfaz web. A lo largo de tres actividades se mejora progresivamente la organización del código, separando responsabilidades y aplicando buenas prácticas de desarrollo.

---

## Objetivo del laboratorio

El objetivo principal es desarrollar una aplicación web con Flask y analizar su evolución en tres etapas:

1. Aplicación básica en un solo archivo.
2. Aplicación organizada con el patrón MVC.
3. Aplicación organizada con arquitectura en capas.

Este enfoque permite comprender por qué es importante separar responsabilidades dentro de un proyecto web.

---

## Tecnologías utilizadas

- Python
- Flask
- HTML
- CSS
- Jinja2
- Visual Studio Code
- Git
- GitHub

---

## Estructura general del proyecto

```text
Lab_Flask/
│
├── README.md
├── .gitignore
│
├── actividad1/
│   ├── app.py
│   ├── requirements.txt
│   └── analisis_actividad1.md
│
├── actividad2/
│   ├── app.py
│   ├── requirements.txt
│   ├── reflexion_mvc.md
│   └── tienda/
│       ├── __init__.py
│       ├── models/
│       │   ├── __init__.py
│       │   └── producto.py
│       ├── controllers/
│       │   ├── __init__.py
│       │   └── producto_controller.py
│       └── templates/
│           ├── base.html
│           └── productos/
│               ├── lista.html
│               └── formulario.html
│
└── actividad3/
    ├── app.py
    ├── config.py
    ├── requirements.txt
    ├── conclusiones.md
    └── tienda/
        ├── __init__.py
        ├── exceptions.py
        ├── models/
        │   ├── __init__.py
        │   └── producto.py
        ├── repositories/
        │   ├── __init__.py
        │   └── producto_repository.py
        ├── services/
        │   ├── __init__.py
        │   └── producto_service.py
        ├── controllers/
        │   ├── __init__.py
        │   └── producto_controller.py
        └── templates/
            ├── base.html
            └── productos/
                ├── lista.html
                └── formulario.html
```

---

## Descripción del proyecto

El sistema desarrollado es una tienda simple de productos.  
Permite visualizar productos y registrar nuevos productos desde un formulario web.

Cada producto contiene:

| Campo | Descripción |
|---|---|
| ID | Identificador único del producto |
| Nombre | Nombre del producto |
| Precio | Precio del producto |

---

# Actividad 1 - Aplicación básica

En la primera actividad se desarrolló una aplicación Flask básica en un solo archivo llamado `app.py`.

En esta versión, todo el código se encuentra concentrado en un único archivo:

- Configuración de Flask.
- Rutas de la aplicación.
- Lista de productos en memoria.
- Lógica para agregar productos.
- HTML.
- CSS.

Esta primera versión permite comprender las limitaciones de tener una aplicación monolítica.

---

## Archivos principales de la Actividad 1

```text
actividad1/
├── app.py
├── requirements.txt
└── analisis_actividad1.md
```

---

## Funcionalidades de la Actividad 1

- Página de inicio.
- Listado de productos.
- Formulario para agregar productos.
- Almacenamiento temporal en memoria.
- Validación básica del formulario.

---

## Análisis de la Actividad 1

El archivo `analisis_actividad1.md` contiene una reflexión sobre los problemas de mantener toda la aplicación en un solo archivo.

Se analizan preguntas como:

- ¿Qué responsabilidades distintas conviven en `app.py`?
- ¿Qué problemas tendría un equipo trabajando sobre ese código?
- ¿Qué ocurre si se quiere cambiar la lista en memoria por una base de datos?
- ¿Cómo se probaría la lógica sin levantar el servidor?

---

# Actividad 2 - Patrón MVC

En la segunda actividad se refactorizó la aplicación utilizando el patrón MVC.

MVC significa:

| Componente | Responsabilidad |
|---|---|
| Modelo | Representa los datos del sistema |
| Vista | Muestra la información al usuario |
| Controlador | Recibe solicitudes y coordina la respuesta |

En esta actividad se separó el código en carpetas y archivos especializados.

---

## Archivos principales de la Actividad 2

```text
actividad2/
├── app.py
├── requirements.txt
├── reflexion_mvc.md
└── tienda/
    ├── __init__.py
    ├── models/
    │   └── producto.py
    ├── controllers/
    │   └── producto_controller.py
    └── templates/
        ├── base.html
        └── productos/
            ├── lista.html
            └── formulario.html
```

---

## Separación MVC aplicada

### Modelo

El modelo se encuentra en:

```text
actividad2/tienda/models/producto.py
```

Este archivo contiene la clase `Producto`, encargada de representar los datos del producto.

---

### Vista

Las vistas se encuentran en:

```text
actividad2/tienda/templates/
```

Estas plantillas HTML muestran el listado de productos y el formulario para agregar nuevos productos.

---

### Controlador

El controlador se encuentra en:

```text
actividad2/tienda/controllers/producto_controller.py
```

Este archivo contiene las rutas relacionadas con productos usando Blueprint.

---

## Ventajas de la Actividad 2

- El código queda más ordenado.
- Las rutas ya no están directamente mezcladas en `app.py`.
- Las vistas HTML están separadas.
- Se utiliza Blueprint para agrupar rutas relacionadas.
- Es más sencillo mantener el proyecto.

---

## Reflexión de la Actividad 2

El archivo `reflexion_mvc.md` explica:

- Qué responsabilidad asume cada componente del MVC.
- Qué ventajas aporta el uso de Blueprints.
- Qué limitaciones siguen existiendo en esta versión.

---

# Actividad 3 - Arquitectura en capas

En la tercera actividad se mejora la estructura aplicando arquitectura en capas.

La aplicación se divide en:

| Capa | Responsabilidad |
|---|---|
| Controller | Recibe solicitudes HTTP y devuelve vistas |
| Service | Contiene reglas de negocio y validaciones |
| Repository | Gestiona el acceso a datos |
| Model | Representa la entidad Producto |
| Templates | Muestran la interfaz al usuario |

---

## Archivos principales de la Actividad 3

```text
actividad3/
├── app.py
├── config.py
├── requirements.txt
├── conclusiones.md
└── tienda/
    ├── __init__.py
    ├── exceptions.py
    ├── models/
    │   └── producto.py
    ├── repositories/
    │   └── producto_repository.py
    ├── services/
    │   └── producto_service.py
    ├── controllers/
    │   └── producto_controller.py
    └── templates/
        ├── base.html
        └── productos/
            ├── lista.html
            └── formulario.html
```

---

## Flujo de la Actividad 3

El flujo de la aplicación es el siguiente:

```text
Usuario
   ↓
Controller
   ↓
Service
   ↓
Repository
   ↓
Model
```

El controlador recibe la solicitud del usuario, el servicio valida las reglas de negocio, el repositorio maneja los datos y el modelo representa el producto.

---

## Validaciones implementadas en la Actividad 3

Las validaciones se encuentran en la capa de servicios:

```text
actividad3/tienda/services/producto_service.py
```

Validaciones implementadas:

- El nombre del producto es obligatorio.
- El nombre debe tener al menos 2 caracteres.
- El precio es obligatorio.
- El precio debe ser numérico.
- El precio debe ser mayor a cero.

---

## Ventajas de la Actividad 3

- Mejor separación de responsabilidades.
- Código más mantenible.
- Mayor facilidad para realizar pruebas.
- Mayor facilidad para cambiar el almacenamiento de datos.
- Menor acoplamiento entre componentes.
- Estructura más cercana a un proyecto profesional.

---

## Conclusiones de la Actividad 3

El archivo `conclusiones.md` contiene una reflexión sobre:

- La importancia de separar la capa de servicios.
- La utilidad de los repositorios.
- Qué cambiaría si se usa una base de datos real.
- Cómo esta arquitectura facilita el trabajo colaborativo.

---

# Instalación del proyecto

## 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

## 2. Entrar a la carpeta principal

```bash
cd Lab_Flask
```

---

# Ejecución de la Actividad 1

## 1. Entrar a la carpeta

```bash
cd actividad1
```

## 2. Crear entorno virtual

```bash
python -m venv venv
```

También se puede usar:

```bash
py -m venv venv
```

## 3. Activar entorno virtual en Windows PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

Si aparece un error de permisos, ejecutar primero:

```bash
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Luego volver a activar:

```bash
.\venv\Scripts\Activate.ps1
```

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 5. Ejecutar la aplicación

```bash
python app.py
```

## 6. Abrir en el navegador

```text
http://127.0.0.1:5000
```

---

# Ejecución de la Actividad 2

Desde la carpeta principal `Lab_Flask`, ingresar a la actividad 2:

```bash
cd actividad2
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

```bash
.\venv\Scripts\Activate.ps1
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar aplicación:

```bash
python app.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

---

# Ejecución de la Actividad 3

Desde la carpeta principal `Lab_Flask`, ingresar a la actividad 3:

```bash
cd actividad3
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

```bash
.\venv\Scripts\Activate.ps1
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar aplicación:

```bash
python app.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

---

# Funcionalidades principales

La aplicación permite:

- Listar productos.
- Agregar productos.
- Validar formularios.
- Mostrar mensajes de error.
- Mostrar mensajes de confirmación.
- Aplicar separación progresiva de responsabilidades.

---

# Comparación entre actividades

| Actividad | Estructura | Característica principal |
|---|---|---|
| Actividad 1 | Un solo archivo | Código monolítico |
| Actividad 2 | MVC | Separación de modelo, vista y controlador |
| Actividad 3 | Capas | Separación entre controlador, servicio, repositorio y modelo |

---

# Archivos de documentación

El proyecto incluye documentación por actividad:

```text
actividad1/analisis_actividad1.md
actividad2/reflexion_mvc.md
actividad3/conclusiones.md
README.md
```

---

# Archivo .gitignore

El archivo `.gitignore` evita subir archivos innecesarios al repositorio.

Archivos ignorados:

```text
venv/
.venv/
__pycache__/
*.pyc
*.pyo
*.pyd
.env
*.db
*.sqlite
*.sqlite3
.vscode/
.DS_Store
Thumbs.db
```

---

# Recomendación para ejecutar las actividades

Cada actividad puede ejecutarse por separado.

Antes de ejecutar una nueva actividad, se recomienda detener la anterior con:

```text
CTRL + C
```

Esto evita conflictos porque todas usan el mismo puerto local:

```text
http://127.0.0.1:5000
```

---

# Estado del proyecto

El proyecto contiene las tres actividades solicitadas:

- Actividad 1 completada.
- Actividad 2 completada.
- Actividad 3 completada.
- Documentación incluida.
- Estructura de carpetas organizada.

---
