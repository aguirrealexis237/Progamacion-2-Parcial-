# ===================================================
# funciones.py - Funciones de lógica de procesamiento
# ===================================================

def obtener_alumnos_desaprobados(matriz: list) -> list:
    desaprobados = []
    for i in range(len(matriz)):
        tiene_desaprobado = False
        for j in range(len(matriz[i])):
            if matriz[i][j] < 7:
                tiene_desaprobado = True
        if tiene_desaprobado:
            desaprobados.append(i + 1)
    return desaprobados


def obtener_alumnos_aplazados(matriz: list) -> list:
    aplazados = []
    for i in range(len(matriz)):
        tiene_aplazo = False
        for j in range(len(matriz[i])):
            if matriz[i][j] < 4:
                tiene_aplazo = True
        if tiene_aplazo:
            aplazados.append(i + 1)
    return aplazados


def calcular_porcentaje_aprobados_desaprobados(matriz: list) -> tuple:
    total_alumnos = len(matriz)
    if total_alumnos == 0:
        return 0.0, 0.0
    desaprobados = obtener_alumnos_desaprobados(matriz)
    cant_desaprobados = len(desaprobados)
    cant_aprobados = total_alumnos - cant_desaprobados

    porcentaje_aprobados = (cant_aprobados * 100) / total_alumnos
    porcentaje_desaprobados = (cant_desaprobados * 100) / total_alumnos

    return porcentaje_aprobados, porcentaje_desaprobados


def obtener_mejor_trimestre(matriz: list) -> tuple:
    promedios = []
    cant_alumnos = len(matriz)
    if cant_alumnos == 0:
        return [], 0.0
    cant_trimestres = len(matriz[0])  # 3 columnas (trimestres)

    for j in range(cant_trimestres):
        suma_trimestre = 0
        for i in range(cant_alumnos):
            suma_trimestre += matriz[i][j]
        promedio = suma_trimestre / cant_alumnos
        promedios.append(promedio)

    max_promedio = promedios[0]
    for k in range(1, len(promedios)):
        if promedios[k] > max_promedio:
            max_promedio = promedios[k]

    trimestres_mejores = []
    for k in range(len(promedios)):
        if promedios[k] == max_promedio:
            trimestres_mejores.append(k + 1)

    return trimestres_mejores, max_promedio
