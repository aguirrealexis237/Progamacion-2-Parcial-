# ===================================================
# salidas_p2.py - Formateo e impresión de listas de egresados
# ===================================================

def mostrar_alumno_formateado(alumno: dict) -> None:
    print(f"  • Legajo: {alumno['legajo']} | {alumno['apellido']}, {alumno['nombre']} | Plan: {alumno['plan']} | Egreso: {alumno['egreso']} | Promedio: {alumno['nota_promedio']:.2f}")


def mostrar_lista_egresados(alumnos: list, titulo: str) -> None:
    print(f"\n--- {titulo} ---")
    if len(alumnos) == 0:
        print("  No se encontraron egresados que cumplan con la condición.")
    else:
        for i in range(len(alumnos)):
            mostrar_alumno_formateado(alumnos[i])


def mostrar_resumen_con_promedio_general(alumnos: list, promedio_general: float, titulo: str) -> None:
    mostrar_lista_egresados(alumnos, titulo)
    if len(alumnos) > 0:
        print(f"NOTA PROMEDIO GENERAL DEL GRUPO: {promedio_general:.2f}")
