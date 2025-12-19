import random
import os

def generate_robust_test_data(total_lines=1000, error_count=100):
    output_path = "data/testformat_robust_2025.txt"
    os.makedirs("data", exist_ok=True)

    # Nombres aleatorios para completar los 10 espacios de TEXT
    names = ["Juan", "Maria", "Pedro", "Andres", "Lucia", "Carlos", "Elena", "Luis"]
    
    # Crear una lista de booleanos para marcar dónde irán los errores
    # Para asegurar la distribución y el máximo de 2 seguidos, usamos un enfoque por bloques
    is_error = [False] * total_lines
    indices = list(range(total_lines))
    random.shuffle(indices)
    
    errors_placed = 0
    for idx in indices:
        if errors_placed >= error_count:
            break
        # Regla: Máximo 2 seguidos (verificamos vecinos)
        consecutive_before = (is_error[idx-1] if idx > 0 else False) and \
                             (is_error[idx-2] if idx > 1 else False)
        consecutive_after = (is_error[idx+1] if idx < total_lines-1 else False) and \
                            (is_error[idx+2] if idx < total_lines-2 else False)
        
        if not (consecutive_before or consecutive_after):
            is_error[idx] = True
            errors_placed += 1

    with open(output_path, "w", encoding="utf-8") as f:
        for i in range(total_lines):
            # Generar datos válidos
            id_val = str(i).zfill(5)
            active_val = random.choice(["0", "1"])
            name_val = random.choice(names).ljust(10)
            
            if is_error[i]:
                # Inyectar error: "ERROR" en lugar de un ID numérico de 5 dígitos
                line = f"ERR0R{active_val}{name_val}\n"
            else:
                line = f"{id_val}{active_val}{name_val}\n"
            
            f.write(line)
    
    print(f"✅ Archivo generado: {output_path}")
    print(f"📊 Líneas totales: {total_lines} | Errores inyectados: {errors_placed}")

if __name__ == "__main__":
    generate_robust_test_data()