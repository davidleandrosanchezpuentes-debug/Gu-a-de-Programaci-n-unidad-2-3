# Guía de Ejercicios — Manejo de Archivos en Python

Repositorio con la resolución modular de la guía práctica sobre manejo de archivos, formatos estructurados (`CSV`, `JSON`) y descriptores de archivo de bajo nivel en Python, utilizando `pathlib` para la gestión de rutas relativas entre carpetas.

## Estructura del repositorio

Cada ejercicio se encuentra organizado en su propia carpeta dentro del directorio principal (`guia programación`), con su script (`eje.py`) y los archivos generados o consultados durante su ejecución:

* `ejer1/` — Estadísticas básicas de un archivo de texto (`ejercicio_1.txt`)
* `ejer2/` — Lectura de la última línea y manejo de archivos vacíos (`vacio_ej2.txt`)
* `ejer3/` — Copia de archivos binarios por bloques (`origen_ej3.bin`, `copia_ej3.bin`)
* `ejer4/` — Registro de eventos con marca de tiempo en modo *append* (`eventos.log`)
* `ejer5/` — Lectura de CSV, cálculo de promedio y nota máxima (`notas.csv`)
* `ejer6/` — Filtrado de registros CSV según disponibilidad (`productos.csv`, `disponibles.csv`)
* `ejer7/` — Conversión de pares `clave=valor` a JSON y reconstrucción a texto (`config.txt`, `config.json`, `config_reconstruido.txt`)
* `ejer8/` — Búsqueda de palabras con numeración de líneas (`texto_ej8.txt`)
* `ejer9/` — Inversión del orden de líneas en archivos pequeños y grandes (`pequeno.txt`, `grande.txt`)
* `ejer10/` — Concatenación ordenada de múltiples archivos con separador (`parte1.txt`, `parte2.txt`, `parte3.txt`, `concatenado.txt`)
* `ejer11/` — Escritura con descriptor de bajo nivel mediante `os.open()`, `os.write()` y `os.close()` (`bajo_nivel.txt`)
* `ejer12/` — Lectura con descriptor de bajo nivel mediante `os.open()`, `os.read()` y decodificación UTF-8
* `ejer13/` — Conversión de descriptor a objeto archivo con `os.fdopen()` y verificación de cierre (`fdopen_log.txt`)

## Temas cubiertos

* Rutas portables y resolución de directorios con `pathlib.Path(__file__)`.
* Lectura y escritura de archivos de texto y binarios (`"r"`, `"w"`, `"a"`, `"rb"`, `"wb"`).
* Procesamiento tabular con el módulo `csv` (`DictReader`, `DictWriter`, `writer`).
* Serialización y deserialización con el módulo `json`.
* Marcas de tiempo con `datetime`.
* Operaciones de E/S de bajo nivel con `os.open`, `os.read`, `os.write`, `os.fdopen` y `os.close`.

## Ejecución

1. Clona o descarga el repositorio en tu equipo.
2. Abre el proyecto en tu editor (por ejemplo, **Visual Studio Code**) o en la terminal.
3. Ejecuta el script correspondiente al ejercicio que desees probar:

```bash
python "guia programación/ejer1/eje.py"