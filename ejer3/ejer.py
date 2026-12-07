# Ejercicio 3: Copiar archivo en binario por bloques

from pathlib import Path


def copiar_binario(origen, destino, tam=8192):
    with open(origen, "rb") as f_in, open(destino, "wb") as f_out:
        while True:
            bloque = f_in.read(tam)
            if not bloque:
                break
            f_out.write(bloque)



carpeta_actual = Path(__file__).resolve().parent
ruta_origen = carpeta_actual / "origen_ej3.bin"
ruta_destino = carpeta_actual / "copia_ej3.bin"

with open(ruta_origen, "wb") as f:
    f.write(b"\x00\x01\x02Bloque binario de prueba\n" * 400)


copiar_binario(ruta_origen, ruta_destino, tam=1024)

print("Origen creado en:", ruta_origen)
print("Copia generada en:", ruta_destino)
print("Tamaño origen (bytes):", ruta_origen.stat().st_size)
print("Tamaño copia (bytes):", ruta_destino.stat().st_size)