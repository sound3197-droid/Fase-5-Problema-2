menu = [
    ["Pizza Margarita", "Comida", 25000],
    ["Hamburguesa Especial", "Comida", 32000],
    ["Ensalada César", "Entrada", 18000],
    ["Jugo Natural", "Bebida", 8000],
    ["Postre de Chocolate", "Postre", 15000],
    ["Alitas BBQ", "Comida", 28000],
    ["Limonada", "Bebida", 6000],
]

CATEGORIA_OBJETIVO = "Comida"
UMBRAL_PRECIO = 20000
DESCUENTO = 0.15  # 15 %


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)
    return precio_base

def mostrar_menu_con_promocion(menu):
    print("=" * 70)
    print(f"{'PRODUCTO':<25}{'PRECIO BASE':>15}{'PRECIO FINAL':>18}")
    print("=" * 70)

    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(categoria, precio_base)
        etiqueta = " (15% dcto)" if precio_final < precio_base else ""
        print(f"{nombre:<25}{precio_base:>15,.0f}{precio_final:>18,.0f}{etiqueta}")

    print("=" * 70)

if __name__ == "__main__":
    mostrar_menu_con_promocion(menu)