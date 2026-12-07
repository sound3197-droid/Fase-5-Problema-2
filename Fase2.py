def mostrar_menu():
    print("PANADERÍA LA ESPIGA")
    print("\nPANES")
    print("1.Pan Integral $2.000")
    print("2.Pan Francés $3.000")
    print("3.Pan de Queso $1.000")
    print("\nPASTELES")
    print("4.Pastel de Chocolate $6.000")
    print("5.Pastel de Manzana $5.000")
def pedir_cantidad(nombre_producto, precio_producto):
    while True:
        try:
            entrada = input(f"  {nombre_producto} (${precio_producto:,}): ")
            cantidad = int(entrada)
            if cantidad < 0:
                print("La cantidad no puede ser negativa. Intente de nuevo.")
                continue
            return cantidad
        except ValueError:
            print("Debe ingresar un número entero. Intente de nuevo.")
def calcular_total(productos):
    total_bruto = 0
    resumen_compra = []
    print("\nIngrese la cantidad de cada producto (0 si no lo desea):")
    for codigo, datos in productos.items():
        nombre_producto = datos["nombre"]
        precio_producto = datos["precio"]

        cantidad = pedir_cantidad(nombre_producto, precio_producto)

        if cantidad > 0:
            subtotal = cantidad * precio_producto
            total_bruto += subtotal
            resumen_compra.append({
                "nombre": nombre_producto,
                "cantidad": cantidad,
                "precio": precio_producto,
                "subtotal": subtotal
            })
    return total_bruto, resumen_compra
def mostrar_resumen(resumen_compra, total_bruto):
    print("RESUMEN DE COMPRA")
    if not resumen_compra:
        print("  No se seleccionaron productos.")
        return
    for item in resumen_compra:
        print(f"  {item['nombre']:<22} x{item['cantidad']:<3} = ${item['subtotal']:,}")
    print(f"  {'TOTAL BRUTO:':<25} ${total_bruto:,}")
def aplicar_descuento(total_bruto):
    limite_descuento = 10000
    porcentaje_descuento = 0.20
    if total_bruto > limite_descuento:
        descuento_aplicado = total_bruto * porcentaje_descuento
        total_final = total_bruto - descuento_aplicado
        return total_final, descuento_aplicado
    else:
        return total_bruto, 0
def mostrar_total_final(total_bruto, total_final, descuento_aplicado):
    print("-" * 50)
    if descuento_aplicado > 0:
        print(f"  {'Descuento (20%):':<25} -${descuento_aplicado:,.0f}")
        print(f"  {'TOTAL A PAGAR:':<25} ${total_final:,.0f}")
        print("\n¡Se aplicó un descuento del 20%!")
    else:
        print(f"  {'TOTAL A PAGAR:':<25} ${total_final:,}")
        print("\nNo se aplicó descuento (total ≤ $10.000)")
    print("¡Gracias por su compra!")
def main():
    productos = {
        1: {"nombre": "Pan Integral",        "precio": 2000},
        2: {"nombre": "Pan Francés",         "precio": 3000},
        3: {"nombre": "Pan de Queso",        "precio": 1000},
        4: {"nombre": "Pastel de Chocolate", "precio": 6000},
        5: {"nombre": "Pastel de Manzana",   "precio": 5000},
    }
    mostrar_menu()
    total_bruto, resumen_compra = calcular_total(productos)
    mostrar_resumen(resumen_compra, total_bruto)
    total_final, descuento_aplicado = aplicar_descuento(total_bruto)
    mostrar_total_final(total_bruto, total_final, descuento_aplicado)
if __name__ == "__main__":
    main()