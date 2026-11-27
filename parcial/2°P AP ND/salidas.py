# ===================================================
# salidas.py - Funciones para la impresión de resultados
# ===================================================

def mostrar_desaprobados(desaprobados: list) -> None:
    if len(desaprobados) == 0:
        print("\nNo existen alumnos desaprobados.")
    else:
        print(f"\nAlumnos desaprobados (al menos una nota < 7): {desaprobados}")


def mostrar_aplazados(aplazados: list) -> None:
    if len(aplazados) == 0:
        print("\nNo existen alumnos con aplazos.")
    else:
        print(f"\nAlumnos con aplazos (al menos una nota < 4): {aplazados}")


def mostrar_porcentajes(pct_aprob: float, pct_desap: float) -> None:
    print(f"\nPorcentaje de alumnos aprobados: {pct_aprob:.2f}%")
    print(f"Porcentaje de alumnos desaprobados: {pct_desap:.2f}%")


def mostrar_mejor_trimestre(mejores: list, max_prom: float) -> None:
    print(f"\nEl mayor promedio del año fue {max_prom:.2f}")
    if len(mejores) == 1:
        print(f"Trimestre con mejor promedio: Trimestre {mejores[0]}")
    else:
        print(f"Empate en mejor promedio entre los Trimestres: {mejores}")
