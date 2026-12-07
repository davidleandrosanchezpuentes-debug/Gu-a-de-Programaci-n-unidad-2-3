
# Ejercicio 8: Buscar una palabra en un archivo

from pathlib import Path


def buscar_palabra(ruta, palabra):
    coincidencias = 0
    with open(ruta, "r", encoding="utf-8") as f:
        for num_linea, linea in enumerate(f, start=1):
            contenido = linea.rstrip("\n")
            if palabra in contenido:
                print(f"Línea {num_linea}: {contenido}")
                coincidencias += 1

    if coincidencias == 0:
        print(f"No se encontró la palabra '{palabra}' en el archivo.")


ruta_texto = Path(__file__).resolve().parent / "texto_ej8.txt"
with open(ruta_texto, "w", encoding="utf-8") as f:
    f.write("Python permite leer y escribir archivos fácilmente.\n")
    f.write("Cada ejercicio se guarda en su propia carpeta.\n")
    f.write("Practicar archivos en Python ayuda mucho.\n")
    f.write("Fin del archivo de prueba.")


palabra_buscar = "Python"
print(f"Buscando '{palabra_buscar}' en {ruta_texto.name}:\n")
buscar_palabra(ruta_texto, palabra_buscar)