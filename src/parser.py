import json
from typing import List, Dict, Any

class FixedWidthParser:
    @staticmethod
    def parse_value(value: str, datatype: str) -> Any:
        value = value.strip()
        if not value and datatype != "TEXT":
            return None

        if datatype == "BOOLEAN":
            return value == "1"
        elif datatype == "INTEGER":
            # Eliminamos el try/except interno para que el error suba al log de main.py
            return int(value) 
        else:
            return value

    @classmethod
    def parse_line(cls, line: str, specs: List[Dict[str, Any]]) -> str:
        """Parsea una sola línea de ancho fijo a un string JSON (NDJSON)."""
        record = {}
        current_pos = 0

        for spec in specs:
            width = spec["width"]
            # Extraer el fragmento basado en el ancho acumulado
            raw_part = line[current_pos : current_pos + width]
            record[spec["name"]] = cls.parse_value(raw_part, spec["datatype"])
            current_pos += width

        return json.dumps(record, ensure_ascii=False)