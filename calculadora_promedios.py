"""
Calculadora de promedios académicos con validaciones y enfoque en ciberseguridad.
"""

def es_nota_valida(entrada):
    """Valida si la entrada es un número flotante entre 1.0 y 7.0."""
    try:
        nota = float(entrada)
        if 1.0 <= nota <= 7.0:
            return True, nota
        else:
            return False, None
    except (ValueError, TypeError):
        return False, None

def clasificar_nota(nota):
    """Clasifica la nota como aprobado o reprobado."""
    return "aprobado" if nota >= 6.0 else "reprobado"

def entrada_segura(prompt):
    """Simula una entrada protegida, evitando caídas por entradas maliciosas."""
    try:
        entrada = input(prompt)
        # Limita el tamaño de la entrada para evitar ataques de buffer overflow
        if len(entrada) > 20:
            print("[!] Entrada demasiado larga. Intenta de nuevo.")
            return None
        # Filtra caracteres potencialmente peligrosos
        if any(c in entrada for c in [';', '|', '&', '$', '`', '\\', '>', '<']):
            print("[!] Caracteres no permitidos detectados. Intenta de nuevo.")
            return None
        return entrada.strip()
    except Exception as e:
        print(f"[!] Error inesperado: {e}")
        return None

def main():
    print("Calculadora de Promedios Académicos (notas entre 1.0 y 7.0)")
    print("Escribe 'fin' para terminar el ingreso de notas.\n")
    notas = []
    aprobados = 0
    reprobados = 0
    while True:
        entrada = entrada_segura("Ingresa una nota o 'fin': ")
        if entrada is None:
            continue
        if entrada.lower() == "fin":
            break
        valida, nota = es_nota_valida(entrada)
        if not valida:
            print("[!] Nota inválida. Debe ser un número entre 1.0 y 7.0.")
            continue
        notas.append(nota)
        estado = clasificar_nota(nota)
        print(f"Nota {nota:.1f}: {estado}")
        if estado == "aprobado":
            aprobados += 1
        else:
            reprobados += 1
    if notas:
        promedio = sum(notas) / len(notas)
        print("\n--- Resultados ---")
        print(f"Total de notas ingresadas: {len(notas)}")
        print(f"Promedio general: {promedio:.2f}")
        print(f"Cantidad de aprobados: {aprobados}")
        print(f"Cantidad de reprobados: {reprobados}")
    else:
        print("No se ingresaron notas válidas.")

if __name__ == "__main__":
    main()
