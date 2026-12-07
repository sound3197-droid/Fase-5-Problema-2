pan_integral = 2000
pan_frances = 3000
pan_queso = 1000
pastel_chocolate = 6000
pastel_manzana = 5000

print("PANADERÍA")
print("Productos disponibles:")
print("1. Pan integral: $2.000")
print("2. Pan francés: $3.000")
print("3. Pan de queso: $1.000")
print("4. Pastel de chocolate: $6.000")
print("5. Pastel de manzana: $5.000")
print("Ingrese la cantidad de cada producto (0 si no lo desea):")
def pedir_cantidad(mensaje):
     while True:
        entrada = input(mensaje)
        if entrada.strip() == "":
            print(" Debes ingresar un número. Intenta de nuevo.")
            continue
        try:
            cantidad = int(entrada)
            if cantidad < 0:
                print(" La cantidad no puede ser negativa. Intenta de nuevo.")
                continue
            return cantidad
        except ValueError:
            print(" Entrada inválida. Debes ingresar un número entero.")

cantidad_integral = pedir_cantidad("Cantidad de panes integrales: ")
cantidad_frances = pedir_cantidad("Cantidad de panes franceses: ")
cantidad_queso = pedir_cantidad("Cantidad de panes de queso: ")
cantidad_chocolate = pedir_cantidad("Cantidad de pasteles de chocolate: ")
cantidad_manzana = pedir_cantidad("Cantidad de pasteles de manzana: ")
total_a_pagar = (
    cantidad_integral * pan_integral
    +cantidad_frances * pan_frances
    +cantidad_queso * pan_queso
    +cantidad_chocolate * pastel_chocolate
    +cantidad_manzana * pastel_manzana
)
if total_a_pagar > 10000:
    descuento = total_a_pagar * 0.20
    total_final = total_a_pagar - descuento
else:
    descuento = 0
    total_final = total_a_pagar
print("TICKET DE COMPRA")
print(f"Total de la compra: ${total_a_pagar}")
print(f"Descuento: ${descuento}")
print(f"Total final a pagar: ${total_final}")