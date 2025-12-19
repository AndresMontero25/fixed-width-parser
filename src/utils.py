import csv
import os
from typing import List, Dict, Any

def load_specification(format_name: str, specs_dir: str) -> List[Dict[str, Any]]:
    """Lee el CSV de especificación y retorna una lista de diccionarios."""
    spec_path = os.path.join(specs_dir, f"{format_name}.csv")
    
    if not os.path.exists(spec_path):
        raise FileNotFoundError(f"No se encontró la especificación: {spec_path}")

    specs = []
    with open(spec_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            specs.append({
                "name": row["column name"],
                "width": int(row["width"]),
                "datatype": row["datatype"].upper()
            })
    return specs

def get_output_path(input_filename: str, output_dir: str) -> str:
    """Genera la ruta de salida cambiando la extensión a .ndjson."""
    base_name = os.path.splitext(input_filename)[0]
    return os.path.join(output_dir, f"{base_name}.ndjson")