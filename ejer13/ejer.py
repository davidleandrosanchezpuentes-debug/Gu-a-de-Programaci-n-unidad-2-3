
# Ejercicio 13: Convertir descriptor en objeto archivo

import os
from pathlib import Path


def escribir_con_fdopen(ruta_archivo, lineas):
    # O_WRONLY: solo escritura | O_CREAT: crear si no existe | O_APPEND: añadir al final
    flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    fd = os.open(ruta_archivo, flags, 0o644)

    
    with os.fdopen(fd, "a", encoding="utf-8") as f:
        for linea in lineas:
            f.write(linea)

    return f.closed


ruta_salida = Path(__file__).resolve().parent / "fdopen_log.txt"
nuevas_lineas = [
    "Línea escrita mediante os.fdopen() en modo append.\n",
    "Segunda línea añadida en esta ejecución.\n",
]

esta_cerrado = escribir_con_fdopen(ruta_salida, nuevas_lineas)

print("Archivo guardado en:", ruta_salida)
print("¿Archivo cerrado tras salir del bloque with?:", esta_cerrado)

with open(ruta_salida, "r", encoding="utf-8") as f:
    print(f.read().strip())