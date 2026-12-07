
# Ejercicio 11: Crear y escribir con descriptor de bajo nivel

import os
from pathlib import Path


def escribir_bajo_nivel(ruta_archivo, datos_bytes):
    # O_WRONLY: solo escritura | O_CREAT: crear si no existe | O_TRUNC: vaciar si ya existe
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    modo = 0o644 
    fd = os.open(ruta_archivo, flags, modo)

    try:
        total_escritos = 0
        total_esperados = len(datos_bytes)

        while total_escritos < total_esperados:
            escritos = os.write(fd, datos_bytes[total_escritos:])
            if escritos == 0:
                raise OSError("os.write() devolvió 0 bytes escritos.")
            total_escritos += escritos

        return total_escritos
    finally:
        os.close(fd)


ruta_salida = Path(__file__).resolve().parent / "bajo_nivel.txt"
contenido = "Primera línea escrita con descriptor de bajo nivel.\nSegunda línea con os.write().\n".encode(
    "utf-8"
)

bytes_guardados = escribir_bajo_nivel(ruta_salida, contenido)

print("Archivo creado en:", ruta_salida)
print("Bytes escritos:", bytes_guardados, "de", len(contenido))

with open(ruta_salida, "r", encoding="utf-8") as f:
    print(f.read().strip())