# ===================================================
# menu.py - Lógica del menú principal
# ===================================================

from entradas import cargar_matriz_manual
from archivos import cargar_matriz_desde_csv, obtener_fecha_actual_str, guardar_matriz_en_csv
from funciones import (
    obtener_alumnos_desaprobados,
    obtener_alumnos_aplazados,
    calcular_porcentaje_aprobados_desaprobados,
    obtener_mejor_trimestre
)
from salidas import (
    mostrar_desaprobados,
    mostrar_aplazados,
    mostrar_porcentajes,
    mostrar_mejor_trimestre
)


def ejecutar_menu():
    matriz = []
    datos_cargados = False
    es_carga_manual = False

    opcion = ""
    while opcion != "6":
        print("\n==========================================")
        print("   SISTEMA DE CALIFICACIONES - PARTE 1    ")
        print("==========================================")
        print("1. Cargar notas")
        print("2. Mostrar alumnos desaprobados (nota < 7)")
        print("3. Mostrar alumnos con aplazos (nota < 4)")
        print("4. Mostrar porcentaje de aprobados y desaprobados")
        print("5. Mostrar trimestre con mejor promedio")
        print("6. Salir")
        print("==========================================")

        opcion = input("Ingrese una opción (1-6): ").strip()

        if opcion == "1":
            print("\nSubmenú de Carga:")
            print("  A. Carga Secuencial Manual")
            print("  B. Carga desde archivo 'notas.csv'")
            subopcion = input("Elija subopción (A/B): ").strip()

            if subopcion == "A" or subopcion == "a":
                matriz = cargar_matriz_manual()
                datos_cargados = True
                es_carga_manual = True
                print("\n[OK] Carga manual finalizada con éxito.")
            elif subopcion == "B" or subopcion == "b":
                matriz = cargar_matriz_desde_csv("notas.csv")
                if len(matriz) > 0:
                    datos_cargados = True
                    es_carga_manual = False
                else:
                    datos_cargados = False
            else:
                print("\nOpción de carga no válida.")
            
            input("\nPresione ENTER para continuar...")

        elif opcion in ("2", "3", "4", "5"):
            if not datos_cargados:
                print("\nERROR: Debe realizar primero la carga de datos (Opción 1) antes de consultar estadísticas.")
            else:
                if opcion == "2":
                    desaprobados = obtener_alumnos_desaprobados(matriz)
                    mostrar_desaprobados(desaprobados)
                elif opcion == "3":
                    aplazados = obtener_alumnos_aplazados(matriz)
                    mostrar_aplazados(aplazados)
                elif opcion == "4":
                    pct_aprob, pct_desap = calcular_porcentaje_aprobados_desaprobados(matriz)
                    mostrar_porcentajes(pct_aprob, pct_desap)
                elif opcion == "5":
                    mejores, max_prom = obtener_mejor_trimestre(matriz)
                    mostrar_mejor_trimestre(mejores, max_prom)
            
            input("\nPresione ENTER para continuar...")

        elif opcion == "6":
            if datos_cargados and es_carga_manual:
                nombre_csv = obtener_fecha_actual_str()
                guardar_matriz_en_csv(matriz, nombre_csv)
            print("\nSaliendo...")

        else:
            print("\nOpción inválida. Intente de nuevo.")
            input("\nPresione ENTER para continuar...")
