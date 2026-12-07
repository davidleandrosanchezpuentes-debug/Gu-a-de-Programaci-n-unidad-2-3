# Ejercicio 5: Leer CSV y calcular promedio

import csv
from pathlib import Path


def analizar_notas(ruta_csv):
    suma_notas = 0.0
    total_estudiantes = 0
    mejor_estudiante = None
    nota_maxima = float("-inf")

    with open(ruta_csv, "r", newline="", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            nombre = fila["nombre"].strip()
            nota = float(fila["nota"])

            suma_notas += nota
            total_estudiantes += 1

            if nota > nota_maxima:
                nota_maxima = nota
                mejor_estudiante = nombre

    if total_estudiantes == 0:
        print("El archivo CSV no contiene registros.")
        return None

    promedio = suma_notas / total_estudiantes
    print(f"Promedio de notas: {promedio:.2f}")
    print(f"Estudiante con la nota más alta: {mejor_estudiante} ({nota_maxima})")
    return promedio, mejor_estudiante, nota_maxima



ruta_notas = Path(__file__).resolve().parent / "notas.csv"
with open(ruta_notas, "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f)
    escritor.writerow(["nombre", "nota"])
    escritor.writerow(["Ana", 17.5])
    escritor.writerow(["Luis", 14.0])
    escritor.writerow(["David", 19.5])


analizar_notas(ruta_notas)