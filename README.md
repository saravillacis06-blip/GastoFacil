# GastoFacil - Sistema de Control de Gastos Personales

## Datos del proyecto
- **Proyecto:** GastoFacil
- **Integrante:** Sara Villacis
- **Asignatura:** Proyecto integrador
- **Fecha:** 7 de diciembre de 2026
- **Lenguaje:** Python

## Objetivo
Desarrollar un programa sencillo que permita registrar y consultar gastos personales para que el usuario pueda conocer cuánto dinero ha gastado y en qué categorias.

## Problema que resuelve
Muchas personas registran sus gastos de manera desordenada o no llevan un control de las pequeñas compras diarias. Esto dificulta conocer el total gastado y reconocer en qué categorias se utiliza el dinero. GastoFacil organiza esta información mediante un menu de opciones.

## Funcionalidades
1. Registrar un gasto con nombre, valor, categoria y descripcion.
2. Mostrar todos los gastos registrados.
3. Filtrar gastos por categoria.
4. Calcular el total de gastos.
5. Identificar el gasto de mayor valor.
6. Salir del programa.

## Tecnologias y contenidos aplicados
- Python 3.
- Variables, listas y diccionarios.
- Funciones.
- Condicionales `if`, `elif` y `else`.
- Ciclos `while` y `for`.
- Operaciones matematicas y validacion de datos.
- GitHub para control de versiones.

## Como ejecutar
1. Instalar Python 3.
2. Descargar o clonar el repositorio.
3. Abrir una terminal dentro de la carpeta del proyecto.
4. Ejecutar:

```bash
python control_gastos.py
```

En algunos equipos Windows puede ser necesario usar `py control_gastos.py`.

## Estructura
```text
GastoFacil/
├── control_gastos.py
├── README.md
└── diagramas/
    ├── casos_de_uso.png
    ├── flujo_menu.png
    └── arquitectura.png
```

## Alcance y limitaciones
El programa funciona desde la consola y mantiene los gastos en memoria mientras esta abierta la ejecucion. Al cerrar el programa, los datos no se guardan en un archivo o base de datos. Esta version no incluye cuentas de usuario ni conexion bancaria.

## Pruebas recomendadas
- Registrar un gasto con un valor positivo.
- Intentar registrar un valor no numerico o menor o igual a cero.
- Mostrar la lista sin haber registrado gastos.
- Filtrar por una categoria existente y por una categoria sin coincidencias.
- Calcular el total con varios gastos.
- Consultar el gasto mayor con la lista vacia y con varios registros.

## Integrante
Sara Villacis
