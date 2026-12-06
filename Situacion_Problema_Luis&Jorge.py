def registrar_venta(nombres, precios, existencias, vendidos):
    print("--- REGISTRAR VENTA ---")
    for i in range(len(nombres)):
        print(i + 1, "-", nombres[i], "(Disponibles:", existencias[i],")")
    num_prod = int(input("Escribe el numero del producto:"))
    
    if num_prod < 1 or num_prod > len(nombres):
        print("Error: ese producto no existe.")
    else:
        indice = num_prod - 1
        cantidad = int(input("Cuantas unidades se van a vender?:"))

        if cantidad == 0:
            print("Error: la cantidad debe ser mayor a 0.")
        elif cantidad > existencias[indice]:
            print("Error: no hay suficiente stock. Solo quedan", existencias[indice])
        else:
            existencias[indice] = existencias[indice] - cantidad
            vendidos[indice] = vendidos[indice] + cantidad
            total = cantidad * precios[indice]
            print("Venta realizada con exito. Total a cobrar: $", total)


def registrar_reabastecimiento(nombres, existencias):
    print("--- REABASTECIMIENTO DE ALMACEN ---")
    for i in range(len(nombres)):
        print(i + 1, "-", nombres[i], "(Stock actual:", existencias[i],")")
    num_prod = int(input("Escribe el numero del producto que llego:"))

    if num_prod < 1 or num_prod > len(nombres):
        print("Error: ese producto no existe.")
    else:
        indice = num_prod - 1
        cantidad = int(input("Cuantas unidades llegaron?: "))

        if cantidad <= 0:
            print("Error: la cantidad debe ser mayor a cero.")
        else:
            existencias[indice] = existencias[indice] + cantidad
            print("Inventario actualizado. Ahora hay", existencias[indice], "unidades de", nombres[indice])


def consultar_inventario(nombres, precios, existencias, vendidos):
    print("--- INVENTARIO ACTUAL MILWAUKEE ---")
    total_dinero_ventas = 0
    total_productos_stock = 0
    mayor_venta = -1
    nombre_mas_vendido = ""

    for i in range(len(nombres)):
        print("Producto:", nombres[i])
        print("  Precio: $", precios[i])
        print("  En existencia:", existencias[i])
        print("  Unidades vendidas:", vendidos[i])
        print("-----------------------------------")
        total_dinero_ventas = total_dinero_ventas + (precios[i] * vendidos[i])
        total_productos_stock = total_productos_stock + existencias[i]
        
        if vendidos[i] > mayor_venta:
            mayor_venta = vendidos[i]
            nombre_mas_vendido = nombres[i]
    print("ESTADISTICAS GENERALES:")
    print("Total de herramientas en almacen:", total_productos_stock)
    print("Dinero total acumulado por ventas: $", total_dinero_ventas)
    print("Producto mas vendido:", nombre_mas_vendido, "con", mayor_venta, "unidades")


def main():
    nombres = ["Taladro Percutor M18","Llave de Impacto M18","Esmeriladora Angular M18","Atornillador M12","Sierra Circular M18"]
    precios = [4850, 5600, 3990, 2750, 5200]
    existencias = [12, 8, 10, 15, 6]
    vendidos = [4, 6, 3, 9, 2]
    opcion = ""

    while opcion != "4":
        print("=== MENU TIENDA MILWAUKEE ===")
        print("1. Registrar una venta")
        print("2. Registrar llegada de articulos al almacen")
        print("3. Consultar el inventario disponible")
        print("4. Salir del programa")
        opcion = input("Elige una opcion:")
        if opcion == "1":
            registrar_venta(nombres, precios, existencias, vendidos)
        elif opcion == "2":
            registrar_reabastecimiento(nombres, existencias)
        elif opcion == "3":
            consultar_inventario(nombres, precios, existencias, vendidos)
        elif opcion == "4":
            print("Saliendo del programa")
        else:
            print("Opcion no valida, intenta de nuevo")


main()