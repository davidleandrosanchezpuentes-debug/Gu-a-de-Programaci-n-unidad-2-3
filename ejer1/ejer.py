
# Ejercicio 1: Contar líneas, palabras y caracteres

from pathlib import Path

#Aqui creo el archivo si no existe 

ruta_archivo = Path(__file__).resolve().parent / "ejercicio_1.txt"

with open(ruta_archivo, "w", encoding="utf-8") as f:
    f.write("Hola mundo\n")
    f.write("Este es una linea de prueba, usando archivos en Python\n")
    f.write("Tercera linea de prueba")



def contar_estadisticas(ruta):
    lineas = 0
    palabras = 0
    caracteres = 0

    with open(ruta, "r", encoding="utf-8") as f:
        for linea in f:
            lineas += 1
            palabras += len(linea.split())
            caracteres += len(linea)

    return (lineas, palabras, caracteres)


# 3. Llamamos a la función y mostramos el resultado
resultado = contar_estadisticas(ruta_archivo)
print("Resultado (líneas, palabras, caracteres):", resultado)