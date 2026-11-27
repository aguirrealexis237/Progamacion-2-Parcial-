# ===================================================
# archivos_p2.py - Lectura y deserialización de archivos JSON
# ===================================================

import json
import os

def cargar_alumnos_desde_json(ruta_archivo: str = "alumnos.json") -> list:
    """
    Deserializa y carga la lista de diccionarios desde el archivo JSON indicado.
    """
    rutas_a_buscar = [ruta_archivo, "alumnos.json"]
    ruta_encontrada = None
    
    for r in rutas_a_buscar:
        if os.path.exists(r):
            ruta_encontrada = r
            break

    if ruta_encontrada is None:
        print(f"\nERROR: No se encontró el archivo '{ruta_archivo}'.")
        print("Asegúrate de colocar 'alumnos.json' en la misma carpeta que el programa.")
        return []

    try:
        archivo = open(ruta_encontrada, "r", encoding="utf-8")
        datos = json.load(archivo)
        archivo.close()
        print(f"\n[OK] Se leyeron {len(datos)} alumnos exitosamente desde '{ruta_encontrada}'.")
        return datos
    except Exception as e:
        print(f"\nERROR al leer el archivo JSON: {e}")
        return []
