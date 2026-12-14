# Sistema de gestión de restaurante

**Autor:** Jhon Gabriel Jimenez Jimenez
**Asignatura:** Programación Orientada a Objetos - Semana 4

## Descripción

Sistema básico en Python que registra los productos y clientes de un restaurante, permite que los clientes pidan productos disponibles y muestra cada pedido con su total.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── producto.py      # Clase Producto
│   └── cliente.py       # Clase Cliente
├── servicios/
│   └── restaurante.py   # Clase Restaurante
└── main.py              # Punto de arranque
README.md
```

- **modelos:** contiene las entidades. `Producto` guarda nombre, categoría, precio y disponibilidad; `Cliente` guarda nombre, cédula y su pedido.
- **servicios:** `Restaurante` registra productos y clientes y muestra la información.
- **main.py:** importa las clases, crea los objetos y coordina la ejecución.

## Cómo ejecutar

```bash
cd restaurante_app
python main.py
```

## Reflexión

Modularizar el software permite que cada archivo tenga una sola responsabilidad, así es más fácil entender el código, encontrar errores y hacer cambios, si cambia algo de los productos, sé que debo revisar `producto.py`. 
El separar modelos, servicios y ejecución también permite reutilizar las clases y hacer crecer el sistema sin mezclar todo en un solo archivo.
