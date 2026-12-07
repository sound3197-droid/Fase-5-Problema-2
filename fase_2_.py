precio_integral = 2000
precio_frances = 3000
precio_queso = 1000
precio_chocolate = 6000
precio_manzana = 5000

print("MENÚ DE LA PANADERÍA")
print(f"Pan Integral: ${precio_integral}")
print(f"Pan Francés: ${precio_frances}")
print(f"Pan de Queso: ${precio_queso}")
print(f"Pastel de Chocolate: ${precio_chocolate}")
print(f"Pastel de Manzana: ${precio_manzana}")

cant_integral = int(input("Cantidad de Pan Integral: "))
cant_frances = int(input("Cantidad de Pan Francés: "))
cant_queso = int(input("Cantidad de Pan de Queso: "))
cant_chocolate = int(input("Cantidad de Pastel de Chocolate: "))
cant_manzana = int(input("Cantidad de Pastel de Manzana: "))

subtotal = (cant_integral * precio_integral) + \
           (cant_frances * precio_frances) + \
           (cant_queso * precio_queso) + \
           (cant_chocolate * precio_chocolate) + \
           (cant_manzana * precio_manzana)
descuento = 0

if subtotal > 10000:
    descuento = subtotal * 0.20
    total_final = subtotal - descuento
    print("\n¡Aplica descuento del 20% por superar los $10.000!")
else:
    total_final = subtotal

print("\nTICKET DE COMPRA")
print(f"Subtotal: ${subtotal:,.0f}")
if descuento > 0:
    print(f"Descuento: ${descuento:,.0f}")
print(f"Total a pagar: ${total_final:,.0f}")