# POO-Alex-Tanguila-Semana-4
# SISTEMA DE GESTIÓN DE RESTAURANTE

**Nombre del estudiante:** Alex Eduardo Tanguila Grefa

## 1. Descripción del proyecto

El presente proyecto consiste en desarrollar un sistema básico de gestión de restaurante utilizando el lenguaje de programación Python y los principios de la Programación Orientada a Objetos (POO).

El sistema permite registrar y administrar información de productos y clientes de un restaurante. Además, permite mostrar los datos registrados de manera organizada en la consola.

Para su desarrollo se utilizaron clases, objetos, atributos, métodos, constructores e importaciones entre diferentes archivos.

## 2. Estructura del proyecto

El proyecto se encuentra organizado de la siguiente manera:

```text
RESTAURANTE_APP/
│
├── Modelos/
│   ├── producto.py
│   └── cliente.py
│
├── Servicios/
│   └── restaurante.py
│
├── main.py
│
└── README.md
```

### Descripción de los archivos

- **Modelos/producto.py:** contiene la clase Producto, encargada de representar los productos del restaurante mediante su nombre, categoría y precio.
- **Modelos/cliente.py:** contiene la clase Cliente, que almacena la información de los clientes, como nombre, teléfono y correo electrónico.
- **Servicios/restaurante.py:** contiene la clase Restaurante, encargada de administrar los productos y clientes registrados.
- **main.py:** es el archivo principal del programa. Permite crear los objetos, agregar productos y clientes y mostrar la información en la consola.
- **README.md:** contiene la descripción general del proyecto, su estructura y una reflexión sobre la organización del software.

## 3. Características implementadas

En el desarrollo del sistema se aplicaron los siguientes elementos de Programación Orientada a Objetos:

- Creación de clases y objetos.
- Uso de constructores `__init__()`.
- Definición de atributos y métodos.
- Implementación del método especial `__str__()`.
- Importación de clases entre diferentes archivos.
- Organización modular del proyecto.
- Registro y visualización de productos y clientes.

## 4. Reflexión sobre la modularización del software

La modularización del software es importante porque permite organizar el código en diferentes archivos y separar las responsabilidades de cada clase. Esto facilita la comprensión, el mantenimiento y la modificación del programa.

En este proyecto, cada archivo cumple una función específica: uno administra los productos, otro registra los clientes y otro se encarga de gestionar el restaurante. De esta manera, se obtiene un programa más ordenado, fácil de comprender y con posibilidades de ampliación en el futuro.

## 5. Conclusión

El desarrollo de este proyecto permitió aplicar los conocimientos de Programación Orientada a Objetos en Python, comprendiendo la importancia de utilizar clases, objetos y módulos para construir programas organizados y funcionales.
