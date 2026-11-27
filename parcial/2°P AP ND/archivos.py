# ===================================================
# archivos.py - Funciones para guardar y leer archivos
# ===================================================

import datetime
import os
from entradas import limpiar_salto_linea, es_entero


def dividir_por_coma(linea: str) -> list:
    """
    Separa los valores de una línea delimitados por comas algorítmicamente (reemplaza a .split(',')).
    """
    elementos = []
    acumulador = ""
    for i in range(len(linea)):
        if linea[i] == ',':
            elementos.append(acumulador)
            acumulador = ""
        else:
            acumulador += linea[i]
    elementos.append(acumulador)
    return elementos


def cargar_matriz_desde_csv(ruta_archivo: str = "notas.csv") -> list:
    """
    Lee el archivo CSV línea por línea y construye la matriz de enteros.
    """
    rutas_a_buscar = [ruta_archivo, "notas.csv", "notas_(1).csv"]
    ruta_encontrada = None
    
    for r in rutas_a_buscar:
        if os.path.exists(r):
            ruta_encontrada = r
            break

    if ruta_encontrada is None:
        print("\nERROR: No se encontró el archivo CSV ('notas.csv' ni 'notas_(1).csv').")
        print("Por favor, asegúrate de colocar el archivo CSV en la misma carpeta que los archivos .py.")
        return []

    matriz = []
    try:
        archivo = open(ruta_encontrada, "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()

        # Omitimos la primera línea (encabezado)
        for i in range(1, len(lineas)):
            linea_limpia = limpiar_salto_linea(lineas[i])
            if len(linea_limpia) > 0:
                valores_str = dividir_por_coma(linea_limpia)
                fila = []
                for val in valores_str:
                    v_limpio = limpiar_salto_linea(val)
                    if es_entero(v_limpio):
                        fila.append(int(v_limpio))
                if len(fila) > 0:
                    matriz.append(fila)

        print(f"\n[OK] Matriz cargada exitosamente desde '{ruta_encontrada}'.")
    except Exception as e:
        print(f"\nERROR al intentar leer el archivo: {e}")
        return []

    return matriz


def obtener_fecha_actual_str() -> str:
    """
    Genera el nombre del archivo de salida con la fecha actual (ej: '24-11-2026.csv').
    """
    fecha = datetime.datetime.now()
    dia = str(fecha.day)
    mes = str(fecha.month)
    anio = str(fecha.year)

    if len(dia) == 1:
        dia = "0" + dia
    if len(mes) == 1:
        mes = "0" + mes

    return f"{dia}-{mes}-{anio}.csv"


def guardar_matriz_en_csv(matriz: list, nombre_archivo: str) -> None:
    """
    Exporta la matriz a un archivo CSV algorítmicamente (sin módulo csv).
    """
    archivo = open(nombre_archivo, "w", encoding="utf-8")
    archivo.write("trimestre1,trimestre2,trimestre3\n")
    
    for i in range(len(matriz)):
        linea = ""
        for j in range(len(matriz[i])):
            linea += str(matriz[i][j])
            if j < len(matriz[i]) - 1:
                linea += ","
        archivo.write(linea + "\n")
        
    archivo.close()
    print(f"\n[OK] Datos guardados exitosamente en '{nombre_archivo}'.")