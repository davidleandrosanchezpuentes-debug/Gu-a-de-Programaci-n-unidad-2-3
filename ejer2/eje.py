# Ejercicio 2: Última línea de un archivo

from pathlib import Path


def ultima_linea(ruta):
    ultima = None
    with open(ruta, "r", encoding="utf-8") as f:
        for linea in f:
            ultima = linea
    return ultima.rstrip("\n") if ultima is not None else None



ruta_ej1 = Path(__file__).resolve().parent.parent / "ejer1" / "ejercicio_1.txt"

print("Última línea:", repr(ultima_linea(ruta_ej1)))

# caso archivo vacío 

ruta_vacio = Path(__file__).resolve().parent / "vacio_ej2.txt"
with open(ruta_vacio, "w", encoding="utf-8") as f:
    pass

print("Archivo vacío:", repr(ultima_linea(ruta_vacio)))