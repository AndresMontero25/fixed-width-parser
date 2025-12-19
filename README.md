# Fixed-Width to NDJSON Parser

Herramienta de consola para transformar archivos de texto de ancho fijo a formato NDJSON basado en especificaciones dinámicas definidas en CSV.

## Requisitos
- Python 3.8 o superior.
- No requiere dependencias externas (usa Standard Library).

## Instalación y Uso
1. Clona o descarga este repositorio.
2. Coloca tus archivos de especificación en `specs/` (ej. `format1.csv`).
3. Coloca tus archivos de datos en `data/` (ej. `format1_2023-01-01.txt`).
4. Ejecuta el script principal:
   ```bash
   python main.py