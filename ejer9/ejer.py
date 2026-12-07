
# Ejercicio 9: Invertir líneas

from pathlib import Path


def invertir_lineas(ruta_entrada, ruta_salida):
    with open(ruta_entrada, "r", encoding="utf-8") as f_in:
        lineas = f_in.readlines()

    # Asegura que la última línea invertida conserve salto de línea si las demás lo tienen
    lineas_invertidas = []
    for linea in reversed(lineas):
        if not linea.endswith("\n"):
            linea = linea + "\n"
        lineas_invertidas.append(linea)

    # Quita el salto de línea final sobrante al final del archivo invertido
    if lineas_invertidas:
        lineas_invertidas[-1] = lineas_invertidas[-1].rstrip("\n")

    with open(ruta_salida, "w", encoding="utf-8") as f_out:
        f_out.writelines(lineas_invertidas)


carpeta_actual = Path(__file__).resolve().parent


pequeno_in = carpeta_actual / "pequeno.txt"
pequeno_out = carpeta_actual / "pequeno_invertido.txt"

with open(pequeno_in, "w", encoding="utf-8") as f:
    f.write("Primera línea\n")
    f.write("Segunda línea\n")
    f.write("Tercera línea")

invertir_lineas(pequeno_in, pequeno_out)

print("=== Archivo pequeño invertido ===")
with open(pequeno_out, "r", encoding="utf-8") as f:
    print(f.read())


grande_in = carpeta_actual / "grande.txt"
grande_out = carpeta_actual / "grande_invertido.txt"

with open(grande_in, "w", encoding="utf-8") as f:
    for i in range(1, 5001):
        f.write(f"Registro número {i}\n")

invertir_lineas(grande_in, grande_out)

with open(grande_out, "r", encoding="utf-8") as f:
    primeras_lineas = [f.readline().strip() for _ in range(3)]

print("=== Archivo grande invertido (primeras 3 líneas) ===")
for l in primeras_lineas:
    print(l)
print("Tamaño archivo grande original (bytes):", grande_in.stat().st_size)
print("Tamaño archivo grande invertido (bytes):", grande_out.stat().st_size)