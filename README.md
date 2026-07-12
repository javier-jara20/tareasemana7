# 🍽️ Restaurante App

## Descripción

**Restaurante App** es una aplicación desarrollada en **Python** aplicando los principios de **Programación Orientada a Objetos (POO)**. El sistema permite administrar productos y clientes de un restaurante mediante un menú interactivo ejecutado desde la consola.

Este proyecto fue desarrollado con una arquitectura modular, separando los modelos, los servicios y el archivo principal, facilitando la organización y el mantenimiento del código.

---

## Objetivos

* Aplicar los conceptos de Programación Orientada a Objetos.
* Utilizar constructores (`__init__`) para crear objetos.
* Implementar el decorador `@property` y los métodos `@setter` para validar atributos.
* Utilizar `@dataclass` para simplificar la creación de la clase Cliente.
* Organizar el proyecto mediante una estructura modular.
* Crear un menú interactivo para registrar, listar y buscar información.

---

## Estructura del proyecto

```text
restaurante_app/
│
├── main.py
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
└── servicios/
    ├── __init__.py
    └── restaurante.py
```

---

## Funcionalidades

El sistema permite realizar las siguientes acciones:

* Registrar productos.
* Listar productos registrados.
* Buscar productos por nombre.
* Registrar clientes.
* Listar clientes registrados.
* Buscar clientes por su identificador.
* Salir del sistema mediante el menú principal.

---

## Clases implementadas

### Producto

Representa un producto del restaurante.

Atributos:

* Nombre
* Categoría
* Precio
* Disponibilidad

Características:

* Constructor `__init__`.
* Uso de `@property`.
* Uso de `@setter`.
* Validaciones para nombre, categoría y precio.
* Método `mostrar_informacion()`.

---

### Cliente

Representa un cliente registrado.

Atributos:

* id_cliente
* nombre
* correo

Características:

* Implementada utilizando `@dataclass`.

---

### Restaurante

Clase encargada de administrar el sistema.

Funciones principales:

* Registrar productos.
* Listar productos.
* Buscar productos.
* Registrar clientes.
* Listar clientes.
* Buscar clientes.

---

## Requisitos

* Python 3.10 o superior.
* No requiere instalar librerías externas.

---

## Ejecución

Desde la carpeta principal del proyecto ejecutar:

```bash
python main.py
```

o en algunos sistemas:

```bash
python3 main.py
```

---

## Menú principal

```text
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Listar productos
3. Buscar producto
----------------------------------------
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
----------------------------------------
7. Salir
```

---

## Tecnologías utilizadas

* Python 3
* Programación Orientada a Objetos (POO)
* Decoradores (`@property` y `@setter`)
* `@dataclass`
* Arquitectura modular

---

## Autor

**Javier Jaramillo**

Universidad Estatal Amazónica

Carrera: Tecnologías de la Información
