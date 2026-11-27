# ===================================================
# funciones_p2.py - Lógica de procesamiento para la Parte 2
# ===================================================

def filtrar_egresados_por_plan(alumnos: list, plan_buscado: int) -> list:
    """
    Retorna una lista con los egresados pertenecientes al plan especificado.
    """
    filtrados = []
    for i in range(len(alumnos)):
        if alumnos[i]["plan"] == plan_buscado:
            filtrados.append(alumnos[i])
    return filtrados


def filtrar_egresados_anteriores_2000(alumnos: list) -> tuple:
    """
    Filtra los egresados con año de egreso anterior a 2000 y calcula
    su nota promedio general (sin usar sum()).
    Retorna una tupla (lista_filtrados, promedio_general).
    """
    filtrados = []
    suma_promedios = 0.0
    
    for i in range(len(alumnos)):
        if alumnos[i]["egreso"] < 2000:
            filtrados.append(alumnos[i])
            suma_promedios += alumnos[i]["nota_promedio"]
            
    cantidad = len(filtrados)
    promedio_general = 0.0
    if cantidad > 0:
        promedio_general = suma_promedios / cantidad
        
    return filtrados, promedio_general


def filtrar_salon_de_la_fama(alumnos: list) -> tuple:
    """
    Filtra los egresados con nota_promedio mayor a 9.0 y calcula
    la nota promedio general de este grupo (sin usar sum()).
    Retorna una tupla (lista_destacados, promedio_general).
    """
    destacados = []
    suma_promedios = 0.0
    
    for i in range(len(alumnos)):
        if alumnos[i]["nota_promedio"] > 9.0:
            destacados.append(alumnos[i])
            suma_promedios += alumnos[i]["nota_promedio"]
            
    cantidad = len(destacados)
    promedio_general = 0.0
    if cantidad > 0:
        promedio_general = suma_promedios / cantidad
        
    return destacados, promedio_general


def ordenar_alumnos_por_apellido_asc(alumnos: list) -> list:
    """
    Ordena una copia de la lista de diccionarios alfabéticamente por apellido (A-Z)
    utilizando el algoritmo de Ordenamiento por Burbuja (Bubble Sort) e intercambios (swap).
    """
    # Creamos una copia manual/superficial de la lista para no alterar el orden original
    lista_ordenada = []
    for i in range(len(alumnos)):
        lista_ordenada.append(alumnos[i])
        
    n = len(lista_ordenada)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            # Comparación directa de cadenas por orden lexicográfico / código ASCII
            if lista_ordenada[j]["apellido"] > lista_ordenada[j + 1]["apellido"]:
                # Intercambio (swap) de elementos
                aux = lista_ordenada[j]
                lista_ordenada[j] = lista_ordenada[j + 1]
                lista_ordenada[j + 1] = aux
                
    return lista_ordenada