
# Ejercicio 7: Convertir texto a JSON y viceversa

import json
from pathlib import Path


def texto_a_json(ruta_txt, ruta_json):
    datos = {}
    with open(ruta_txt, "r", encoding="utf-8") as f:
        for linea in f:
            linea_limpia = linea.strip()
            if linea_limpia and "=" in linea_limpia:
                clave, valor = linea_limpia.split("=", 1)
                datos[clave.strip()] = valor.strip()

    with open(ruta_json, "w", encoding="utf-8") as f_json:
        json.dump(datos, f_json, indent=4, ensure_ascii=False)


def json_a_texto(ruta_json, ruta_txt_salida):
    with open(ruta_json, "r", encoding="utf-8") as f_json:
        datos = json.load(f_json)

    with open(ruta_txt_salida, "w", encoding="utf-8") as f_txt:
        for clave, valor in datos.items():
            f_txt.write(f"{clave}={valor}\n")



carpeta_actual = Path(__file__).resolve().parent
ruta_txt = carpeta_actual / "config.txt"
ruta_json = carpeta_actual / "config.json"
ruta_txt_vuelta = carpeta_actual / "config_reconstruido.txt"

with open(ruta_txt, "w", encoding="utf-8") as f:
    f.write("host=localhost\n")
    f.write("puerto=5432\n")
    f.write("entorno=desarrollo\n")

texto_a_json(ruta_txt, ruta_json)
json_a_texto(ruta_json, ruta_txt_vuelta)

print("Archivo JSON generado:", ruta_json)
with open(ruta_json, "r", encoding="utf-8") as f:
    print(f.read().strip())

print("\nArchivo de texto reconstruido:", ruta_txt_vuelta)
with open(ruta_txt_vuelta, "r", encoding="utf-8") as f:
    print(f.read().strip())