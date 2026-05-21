def evaluar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe_sesiones():
    matriz_sesiones = [
        {"id": 101, "duracion": 200, "clics": 10},
        {"id": 102, "duracion": 45, "clics": 5},
        {"id": 103, "duracion": 120, "clics": 6},
        {"id": 104, "duracion": 190, "clics": 2},
        {"id": 105, "duracion": 150, "clics": 9}
    ]
    
    print("=" * 40)
    print("   INFORME DE COMPROMISO DE CLIENTES     ")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-" * 40)
    
    for sesion in matriz_sesiones:
        clasificacion = evaluar_compromiso(sesion["duracion"], sesion["clics"])
        print(f"{sesion['id']:<15}{clasificacion:<15}")
        
    print("=" * 40)

if __name__ == "__main__":
    generar_informe_sesiones()