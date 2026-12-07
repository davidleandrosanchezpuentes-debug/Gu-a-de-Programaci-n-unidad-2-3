
# Ejercicio 6: Filtrar y escribir CSV

import csv
from pathlib import Path


def filtrar_disponibles(ruta_entrada, ruta_salida):
    with open(ruta_entrada, "r", newline="", encoding="utf-8") as f_in, open(
        ruta_salida, "w", newline="", encoding="utf-8"
    ) as f_out:
        lector = csv.DictReader(f_in)
        escritor = csv.DictWriter(f_out, fieldnames=lector.fieldnames)
        escritor.writeheader()

        for fila in lector:
            stock = int(fila["stock"])
            if stock > 0:
                escritor.writerow(fila)



carpeta_actual = Path(__file__).resolve().parent
ruta_productos = carpeta_actual / "productos.csv"
ruta_disponibles = carpeta_actual / "disponibles.csv"

with open(ruta_productos, "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f)
    escritor.writerow(["nombre", "precio", "stock"])
    escritor.writerow(["Teclado", 25.50, 10])
    escritor.writerow(["Mouse", 12.00, 0])
    escritor.writerow(["Monitor", 160.00, 4])
    escritor.writerow(["Audifonos", 18.75, 0])


filtrar_disponibles(ruta_productos, ruta_disponibles)

print("Archivo origen:", ruta_productos)
print("Archivo filtrado:", ruta_disponibles)
print("\n--- Contenido de disponibles.csv ---")
with open(ruta_disponibles, "r", encoding="utf-8") as f:
    print(f.read().strip())