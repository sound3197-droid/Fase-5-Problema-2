FILAS = 5
ASIENTOS_POR_FILA = 10

def inicializar_sala():
    """Inicializa la sala de forma independiente para cada fila."""
    # CORRECCIÓN: Evita que todas las filas apunten a la misma lista en memoria
    return [[0] * ASIENTOS_POR_FILA for _ in range(FILAS)]

def mostrar_sala(sala):
    """Imprime el estado actual de la sala con etiquetas."""
    print("\n--- Estado de la Sala ---")
    # Etiquetas de asientos en la parte superior
    print("    " + " ".join(f"A{i+1:2}" for i in range(ASIENTOS_POR_FILA)))
    
    for f in range(FILAS):  # CORRECCIÓN: Antes era range(FILAS - 1), omitía la última fila
        print(f"F{f+1}:", end=" ")
        for estado in sala[f]:
            simbolo = ""
            if estado == 0:
                simbolo = " D"
            elif estado == 1:
                simbolo = " V"
            elif estado == 2:
                simbolo = " R"
            print(simbolo, end="")
        print()

def validar_asiento(sala, fila, asiento):
    """Valida que la fila y el asiento estén en el rango correcto (1-5 y 1-10)."""
    # CORRECCIÓN: Asiento debe ser >= 1 y <= 10 (antes evaluaba 0 a 9)
    if 1 <= fila <= FILAS and 1 <= asiento <= ASIENTOS_POR_FILA:
        return 1
    else:
        return 0

def obtener_precio(fila):
    """Retorna el precio entero según la fila."""
    # CORRECCIÓN: 'fila == 1 or 2' siempre era True. Se usa 'in (1, 2)'. Retorna enteros.
    if fila in (1, 2):
        return 8000
    elif fila in (3, 4):
        return 6000
    elif fila == 5:
        return 4000
    return 0

def vender_asiento(sala, fila, asiento):
    """Vende un asiento disponible y retorna el precio."""
    if validar_asiento(sala, fila, asiento) == 0:
        return 0

    indice_fila = fila - 1
    indice_asiento = asiento - 1  # CORRECCIÓN: Faltaba restar 1 para ajustar el índice

    if sala[indice_fila][indice_asiento] == 0:
        sala[indice_fila][indice_asiento] = 1
        return obtener_precio(fila)
    else:
        return 0

def devolver_asiento(sala, fila, asiento):
    """Gestiona la devolución y penalidades."""
    if validar_asiento(sala, fila, asiento) == 0:
        return 0

    indice_fila = fila - 1
    indice_asiento = asiento - 1
    precio_base = obtener_precio(fila)
    
    if sala[indice_fila][indice_asiento] == 1:
        sala[indice_fila][indice_asiento] = 2
        penalidad = precio_base * 0.20
        return penalidad
    elif sala[indice_fila][indice_asiento] == 2:
        sala[indice_fila][indice_asiento] = 0
        return -1  # Indica devolución completada
    else:
        return 0

def menu_principal():
    sala_cine = inicializar_sala()
    ingreso_neto = 0
    total_penalidades = 0
    total_reembolsos = 0  # MEJORA: Para calcular el neto real al final
    opcion = 0

    while opcion != 4:
        print("\n==============================")
        print("      Menú: Cine Full")  # CORRECCIÓN: Faltaban las comillas de cierre
        print("==============================")
        print("1. Venta de Asiento.")
        print("2. Recolección/Devolución de Asiento.")
        print("3. Mostrar Estado de la Sala.")
        print("4. Salir.")

        try:
            opcion = int(input("¿Cuál es su opción? "))
        except ValueError:
            print("Opción no válida. Ingrese un número.")
            continue

        if opcion == 1:
            print("\n--- VENTA DE ENTRADAS ---")
            try:
                f = int(input("Ingrese el número de Fila (1-5): "))
                a = int(input("Ingrese el número de Asiento (1-10): "))
            except ValueError:
                print("Fila o Asiento deben ser números.")
                continue
                
            precio_venta = vender_asiento(sala_cine, f, a)
            if precio_venta != 0:
                ingreso_neto += precio_venta
                print(f"Venta exitosa. Asiento F{f}-A{a} vendido por ${precio_venta}.")
            else:
                print(f"Error en la venta: Asiento no disponible o inválido.")

        elif opcion == 2:
            print("\n--- RECOLECCIÓN/DEVOLUCIÓN ---")
            try:
                f = int(input("Ingrese el número de Fila (1-5): "))
                a = int(input("Ingrese el número de Asiento (1-10): "))
            except ValueError:
                print("Fila o Asiento deben ser números.")
                continue

            resultado = devolver_asiento(sala_cine, f, a)

            if resultado > 0:
                total_penalidades += resultado
                print(f"Devolución solicitada para F{f}-A{a}. Penalidad aplicada: ${resultado:.2f}.")
            elif resultado == -1:
                # MEJORA: Acumulamos el 80% del valor que se le devuelve al cliente
                total_reembolsos += (obtener_precio(f) * 0.80)
                print(f"Devolución completada para F{f}-A{a}. Asiento disponible de nuevo.")
            else:
                print(f"El asiento F{f}-A{a} no se puede procesar (No está vendido o reservado).")

        elif opcion == 3:
            mostrar_sala(sala_cine)

        elif opcion == 4:
            # MEJORA: Restamos los reembolsos al ingreso bruto acumulado
            neto_final = ingreso_neto - total_reembolsos
            
            print("\n--- RESUMEN DEL DÍA ---")
            print(f"Ingreso Total Neto: ${neto_final:.2f}")
            print(f"Total de Penalidades Acumuladas: ${total_penalidades:.2f}")
            print("¡Gracias por usar el sistema!")
            
        else:
            print("Opción no reconocida.")

if __name__ == "__main__":
    menu_principal()