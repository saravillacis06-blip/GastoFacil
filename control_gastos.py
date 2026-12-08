# GastoFacil - Sistema de Control de Gastos Personales
# Proyecto integrador - Python

gastos = []


def registrar_gasto():
    print("\n--- REGISTRAR GASTO ---")
    nombre = input("Nombre del gasto: ").strip()
    while nombre == "":
        print("El nombre no puede quedar vacio.")
        nombre = input("Nombre del gasto: ").strip()

    while True:
        try:
            valor = float(input("Valor del gasto ($): "))
            if valor > 0:
                break
            print("El valor debe ser mayor que cero.")
        except ValueError:
            print("Ingrese un numero valido.")

    categoria = input("Categoria (alimentacion, transporte, estudios, otros): ").strip().lower()
    while categoria == "":
        print("La categoria no puede quedar vacia.")
        categoria = input("Categoria: ").strip().lower()

    descripcion = input("Descripcion: ").strip()

    gasto = {
        "nombre": nombre,
        "valor": valor,
        "categoria": categoria,
        "descripcion": descripcion
    }
    gastos.append(gasto)
    print("Gasto registrado correctamente.")


def mostrar_gastos():
    print("\n--- LISTA DE GASTOS ---")
    if len(gastos) == 0:
        print("Todavia no hay gastos registrados.")
    else:
        for numero, gasto in enumerate(gastos, start=1):
            print(f"{numero}. {gasto['nombre']} | ${gasto['valor']:.2f} | "
                  f"{gasto['categoria']} | {gasto['descripcion']}")


def filtrar_categoria():
    print("\n--- BUSCAR POR CATEGORIA ---")
    categoria_buscada = input("Escriba la categoria: ").strip().lower()
    encontrados = 0
    for gasto in gastos:
        if gasto["categoria"] == categoria_buscada:
            print(f"{gasto['nombre']} - ${gasto['valor']:.2f} - {gasto['descripcion']}")
            encontrados += 1
    if encontrados == 0:
        print("No se encontraron gastos en esa categoria.")


def calcular_total():
    total = 0
    for gasto in gastos:
        total += gasto["valor"]
    print(f"\nTotal de gastos registrados: ${total:.2f}")


def gasto_mayor():
    if len(gastos) == 0:
        print("\nNo hay gastos para comparar.")
    else:
        mayor = gastos[0]
        for gasto in gastos:
            if gasto["valor"] > mayor["valor"]:
                mayor = gasto
        print("\n--- GASTO DE MAYOR VALOR ---")
        print(f"{mayor['nombre']} - ${mayor['valor']:.2f} - {mayor['categoria']}")


def mostrar_menu():
    print("\n========== GASTOFACIL ==========")
    print("1. Registrar un gasto")
    print("2. Mostrar todos los gastos")
    print("3. Buscar gastos por categoria")
    print("4. Calcular el total de gastos")
    print("5. Consultar el gasto de mayor valor")
    print("6. Salir")


def ejecutar_programa():
    opcion = ""
    while opcion != "6":
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_gasto()
        elif opcion == "2":
            mostrar_gastos()
        elif opcion == "3":
            filtrar_categoria()
        elif opcion == "4":
            calcular_total()
        elif opcion == "5":
            gasto_mayor()
        elif opcion == "6":
            print("Gracias por utilizar GastoFacil.")
        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_programa()
