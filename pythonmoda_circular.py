inventario_actual = 0
ventas_del_dia = 0.0
agua_ahorrada = 0
prendas_taller = 0
cantidad_disponible = 0
nombre = "Sin registrar"
codigo_guardado = ""
precio = 0.0
estado = 1
seguir = True

print(f"Inventario cargado. Prendas: {inventario_actual}")

while seguir:
    print("\n====================================================")
    print("       SISTEMA DE MODA CIRCULAR Y UPCYCLING")
    print("====================================================")
    print("1. Registrar lote de prendas")
    print("2. Consultar catálogo sostenible")
    print("3. Buscar prenda por código")
    print("4. Registrar venta circular")
    print("5. Finalizar reacondicionamiento (Taller -> Tienda)")
    print("6. Calcular valor e impacto ambiental")
    print("7. Alertas de prendas en taller")
    print("8. Generar reporte de sostenibilidad")
    print("9. Salir (Guardar)")
    print("====================================================")

    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        print("\n--- Registrar Prenda ---")
        codigo_guardado = input("Ingrese el código de la prenda: ")
        nombre = input("Ingrese el nombre de la prenda: ")
        precio = float(input("Ingrese el precio de la prenda ($): ").replace(",", "."))
        cantidad = int(input("Ingrese la cantidad inicial: "))
        estado = int(input("Estado (1 = Lista para venta, 2 = Requiere Upcycling): "))

        if estado == 2:
            prendas_taller = prendas_taller + cantidad
        else:
            cantidad_disponible = cantidad_disponible + cantidad

        print(f"Prenda registrada en catálogo: {nombre}")
        input("\nPresione Enter para continuar...")
    elif opcion == "2":
        print("\n--- Consultar Inventario ---")
        print("Mostrando prendas disponibles para venta y prendas en proceso de upcycling:")
        print(f"Prenda registrada: {nombre} | Código: {codigo_guardado} | Precio unitario: ${precio:.2f}")
        print(f"Stock en tienda: {cantidad_disponible} | En taller de upcycling: {prendas_taller}")
        input("\nPresione Enter para continuar...")
    elif opcion == "3":
        print("\n--- Buscar Prenda ---")
        codigo_buscar = input("Código a buscar: ")

        if codigo_buscar == codigo_guardado and codigo_guardado != "":
            print(f"Prenda encontrada: {nombre} (Código: {codigo_buscar})")
            if estado == 2:
                print("Aviso: Esta prenda está actualmente en el taller de rediseño.")
        else:
            print("No se encontró una prenda con ese código.")
        input("\nPresione Enter para continuar...")
    elif opcion == "4":
        print("\n--- Registrar Venta ---")
        codigo_venta = input("Código de la prenda vendida: ")
        cantidad_venta = int(input("Cantidad a vender: "))

        if cantidad_venta <= cantidad_disponible:
            cantidad_disponible = cantidad_disponible - cantidad_venta
            total_venta = cantidad_venta * precio
            agua_venta = cantidad_venta * 2700
            agua_ahorrada = agua_ahorrada + agua_venta
            ventas_del_dia = ventas_del_dia + total_venta

            print(f"Venta registrada. Total: ${total_venta:.2f} | Agua ahorrada: {agua_venta} litros")
        else:
            print("No hay suficiente inventario para esa venta.")
        input("\nPresione Enter para continuar...")
    elif opcion == "5":
        print("\n--- Finalizar Reacondicionamiento (Taller -> Tienda) ---")
        codigo_taller = input("Código de la prenda: ")
        cantidad_lista = int(input("Cantidad de prendas listas del taller: "))

        if cantidad_lista <= prendas_taller:
            prendas_taller = prendas_taller - cantidad_lista
            cantidad_disponible = cantidad_disponible + cantidad_lista
            print(f"Prendas movidas a tienda. Nuevo stock disponible: {cantidad_disponible}")
        else:
            print("Error: No hay suficientes prendas en el taller.")
        input("\nPresione Enter para continuar...")
    elif opcion == "6":
        print("\n=== VALOR DE INVENTARIO E IMPACTO AMBIENTAL ===")
        valor_inventario = cantidad_disponible * precio
        print(f"Valor total de prendas en tienda: ${valor_inventario:.2f}")
        print(f"Impacto ambiental acumulado: {agua_ahorrada} litros de agua ahorrados")
        input("\nPresione Enter para continuar...")
    elif opcion == "7":
        print("\n=== ALERTAS DEL TALLER DE UPCYCLING ===")
        if prendas_taller > 0:
            print(f"ALERTA: Hay {prendas_taller} prendas pendientes de reacondicionamiento en el taller.")
        else:
            print("Todo al día: No hay prendas pendientes en el taller.")
        input("\nPresione Enter para continuar...")
    elif opcion == "8":
        print("\n=== REPORTE GENERAL DE SOSTENIBILIDAD Y VENTAS ===")
        print(f"Prendas disponibles en tienda: {cantidad_disponible}")
        print(f"Prendas en taller de upcycling: {prendas_taller}")
        print(f"Ingresos por ventas circulares: ${ventas_del_dia:.2f}")
        print(f"Total de agua ahorrada al planeta: {agua_ahorrada} litros")
        input("\nPresione Enter para continuar...")
    elif opcion == "9":
        print(f"\nGuardando registro circular... Gracias por ahorrar {agua_ahorrada} litros de agua hoy.")
        print("Sistema de Moda Circular cerrado. Hasta pronto.")
        seguir = False
    else:
        print("\nOpción no válida. Elija un número del 1 al 9.")
        input("Presione Enter para continuar...")