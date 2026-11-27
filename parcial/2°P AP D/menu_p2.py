# ===================================================
# menu_p2.py - Menú de navegación interactivo para la Parte 2
# ===================================================

from entradas_p2 import pedir_plan_validado
from archivos_p2 import cargar_alumnos_desde_json
from funciones_p2 import (
    filtrar_egresados_por_plan,
    filtrar_egresados_anteriores_2000,
    filtrar_salon_de_la_fama,
    ordenar_alumnos_por_apellido_asc
)
from salidas_p2 import (
    mostrar_lista_egresados,
    mostrar_resumen_con_promedio_general
)


def ejecutar_menu_p2():
    lista_alumnos = []
    datos_cargados = False

    opcion = ""
    while opcion != "6":
        print("\n==========================================")
        print("  SISTEMA DE EGRESADOS (PARTE 2 - PROMOCIÓN)")
        print("==========================================")
        print("1. Cargar alumnos desde 'alumnos.json'")
        print("2. Mostrar egresados por plan (1991, 2003, 2024)")
        print("3. Mostrar egresados anteriores al año 2000")
        print("4. Salón de la Fama (Nota promedio > 9.0)")
        print("5. Mostrar alumnos ordenados por apellido (A-Z)")
        print("6. Salir")
        print("==========================================")

        opcion = input("Ingrese una opción (1-6): ")

        if opcion == "1":
            nuevos_alumnos = cargar_alumnos_desde_json("alumnos.json")
            if len(nuevos_alumnos) > 0:
                if datos_cargados and len(lista_alumnos) > 0:
                    print("\nYa existen alumnos en memoria:")
                    print("  A. Sobreescribir la lista con los datos del archivo")
                    print("  B. Mantener y agregar los nuevos alumnos")
                    modo = input("Elija opción (A/B): ")
                    if modo == "A" or modo == "a":
                        lista_alumnos = nuevos_alumnos
                        print("[OK] Lista sobreescrita con éxito.")
                    elif modo == "B" or modo == "b":
                        for i in range(len(nuevos_alumnos)):
                            lista_alumnos.append(nuevos_alumnos[i])
                        print(f"[OK] Se agregaron {len(nuevos_alumnos)} alumnos. Total en lista: {len(lista_alumnos)}")
                    else:
                        print("Opción no válida. Se mantuvo la carga por defecto.")
                        lista_alumnos = nuevos_alumnos
                else:
                    lista_alumnos = nuevos_alumnos

                datos_cargados = True

            input("\nPresione ENTER para continuar...")

        elif opcion in ("2", "3", "4", "5"):
            if not datos_cargados or len(lista_alumnos) == 0:
                print("\nERROR: Debe realizar la carga de alumnos (Opción 1) antes de consultar estadísticas.")
            else:
                if opcion == "2":
                    plan = pedir_plan_validado()
                    filtrados = filtrar_egresados_por_plan(lista_alumnos, plan)
                    if len(filtrados) == 0:
                        print(f"\nNo hay alumnos recibidos del plan {plan} todavía.")
                    else:
                        mostrar_lista_egresados(filtrados, f"Egresados Plan {plan}")

                elif opcion == "3":
                    anteriores, prom_gen = filtrar_egresados_anteriores_2000(lista_alumnos)
                    mostrar_resumen_con_promedio_general(
                        anteriores, prom_gen, "Egresados Anteriores al Año 2000"
                    )

                elif opcion == "4":
                    destacados, prom_gen = filtrar_salon_de_la_fama(lista_alumnos)
                    mostrar_resumen_con_promedio_general(
                        destacados, prom_gen, "Salón de la Fama (Promedio > 9.0)"
                    )

                elif opcion == "5":
                    lista_ordenada = ordenar_alumnos_por_apellido_asc(lista_alumnos)
                    mostrar_lista_egresados(lista_ordenada, "Egresados Ordenados por Apellido (A-Z)")

            input("\nPresione ENTER para continuar...")

        elif opcion == "6":
            print("\nSaliendo...")

        else:
            print("\nOpción inválida. Intente de nuevo.")
            input("\nPresione ENTER para continuar...")