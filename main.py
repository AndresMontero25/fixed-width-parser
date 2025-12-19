import os
import logging
from src.utils import load_specification, get_output_path
from src.parser import FixedWidthParser

# Configuración del Logger
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("process.log"), # Guarda en archivo
        logging.StreamHandler()            # Muestra en consola
    ]
)

def process_files():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    SPECS_DIR = os.path.join(BASE_DIR, "specs")
    OUTPUT_DIR = os.path.join(BASE_DIR, "output")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    logging.info("--- Iniciando proceso de conversión ---")

    for filename in os.listdir(DATA_DIR):
        if not filename.endswith(".txt"):
            continue

        try:
            format_name = filename.split('_')[0]
            specs = load_specification(format_name, SPECS_DIR)
            input_path = os.path.join(DATA_DIR, filename)
            output_path = get_output_path(filename, OUTPUT_DIR)

            with open(input_path, 'r', encoding='utf-8') as infile, \
                 open(output_path, 'w', encoding='utf-8') as outfile:
                
                for line_num, line in enumerate(infile, 1):
                    if not line.strip(): continue
                    
                    try:
                        # Aquí pasamos el line_num para un log más detallado si fallara
                        json_line = FixedWidthParser.parse_line(line.rstrip('\n\r'), specs)
                        outfile.write(json_line + '\n')
                    except Exception as e:
                        logging.error(f"Error en {filename} línea {line_num}: {e}")

            logging.info(f"Archivo procesado con éxito: {filename}")

        except Exception as e:
            logging.critical(f"No se pudo procesar el archivo {filename}: {e}")

if __name__ == "__main__":
    process_files()