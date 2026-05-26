def calcular_y_clasificar_horas(matriz_recursos):
    """
    Calcula el total de horas semanales por recurso y clasifica la jornada.
    Entrada: matriz_recursos = [[nombre, Lunes, Martes, Miércoles, Jueves, Viernes], ...]
    """
    umbral = 40

    for fila in matriz_recursos:
        nombre = fila[0]
        horas_dias = fila[1:6]   # horas de Lunes a Viernes
        total_horas = sum(horas_dias)

        if total_horas > umbral:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar o inferior"

        print(f"{nombre}: {total_horas} horas semanales — {clasificacion}")


# --- Matriz de 4 recursos (Nombre, Lunes, Martes, Miércoles, Jueves, Viernes)
matriz_recursos = [
    ["María",  8,  8,  8,  8,  8],   # 40 horas
    ["Juan",  10,  9, 10,  8,  9],   # 46 horas → sobretiempo
    ["Ana",    7,  7,  7,  7,  7],   # 35 horas
    ["Carlos", 9,  9,  9,  9,  9]    # 45 horas → sobretiempo
]

# --- Llamado a la función
calcular_y_clasificar_horas(matriz_recursos)