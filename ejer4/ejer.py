# Ejercicio 4: Registro de eventos con append

from datetime import datetime
from pathlib import Path


def registrar_evento(ruta_log):
    mensaje = input("Ingresa el mensaje del evento: ")
    marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(ruta_log, "a", encoding="utf-8") as f:
        f.write(f"[{marca_tiempo}] {mensaje}\n")


ruta_eventos = Path(__file__).resolve().parent / "eventos.log"
registrar_evento(ruta_eventos)

print("Evento guardado en:", ruta_eventos)
print("\n--- Contenido actual de eventos.log ---")
with open(ruta_eventos, "r", encoding="utf-8") as f:
    print(f.read().strip())