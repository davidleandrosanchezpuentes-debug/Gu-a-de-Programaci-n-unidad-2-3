
# Ejercicio 10: Concatenar varios archivos

from pathlib import Path


def concatenar_archivos(rutas, ruta_salida, separador="\n" + ("-" * 40) + "\n"):
    with open(ruta_salida, "w", encoding="utf-8") as f_out:
        for indice, ruta in enumerate(rutas):
            if indice > 0:
                f_out.write(separador)

            with open(ruta, "r", encoding="utf-8") as f_in:
                f_out.write(f_in.read())


carpeta_actual = Path(__file__).resolve().parent


arch1 = carpeta_actual / "parte1.txt"
arch2 = carpeta_actual / "parte2.txt"
arch3 = carpeta_actual / "parte3.txt"
salida = carpeta_actual / "concatenado.txt"

with open(arch1, "w", encoding="utf-8") as f:
    f.write("Contenido del primer archivo.")

with open(arch2, "w", encoding="utf-8") as f:
    f.write("Contenido del segundo archivo.")

with open(arch3, "w", encoding="utf-8") as f:
    f.write("Contenido del tercer archivo.")


lista_rutas = [arch1, arch2, arch3]
concatenar_archivos(lista_rutas, salida)

print("Archivo concatenado guardado en:", salida)
print("\n--- Resultado final ---")
with open(salida, "r", encoding="utf-8") as f:
    print(f.read())