suma_horas = 0
suma_edades = 0
dep, cul, noti, peli, paga_si = 0, 0, 0, 0, 0

N = int(input("Cantidad de personas (N): "))

for i in range(N):
    print(f"\nPersona {i+1}:")
    horas = float(input("Horas de TV: "))
    canal = input("Canal (deportivo/cultural/noticias/peliculas): ").lower()
    paga = input("¿Paga más de 50.000? (si/no): ").lower()
    edad = int(input("Edad: "))
    
    suma_horas += horas
    suma_edades += edad
    
    if canal == "deportivo": dep += 1
    elif canal == "cultural": cul += 1
    elif canal == "noticias": noti += 1
    elif canal == "peliculas": peli += 1
        
    if paga == "si": paga_si += 1

print("\nRESULTADOS")
print(f"Promedio horas: {suma_horas / N:.2f}")
print(f"Promedio edades: {suma_edades / N:.2f}")
print(f"Deportivo: {dep} | Cultural: {cul} | Noticias: {noti} | Películas: {peli}")
print(f"Dispuestos a pagar más: {paga_si}")