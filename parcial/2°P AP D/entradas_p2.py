# ===================================================
# entradas_p2.py - Funciones de validación e ingreso de opciones
# ===================================================

def limpiar_caracteres_invisibles(cadena: str) -> str:
    cadena_limpia = ""
    for i in range(len(cadena)):
        if cadena[i] != '\n' and cadena[i] != '\r' and cadena[i] != ' ' and cadena[i] != '\t':
            cadena_limpia += cadena[i]
    return cadena_limpia


def es_entero(cadena: str) -> bool:
    cadena = limpiar_caracteres_invisibles(cadena)
    if len(cadena) == 0:
        return False
    for i in range(len(cadena)):
        if cadena[i] < '0' or cadena[i] > '9':
            return False
    return True


def pedir_plan_validado() -> int:
    plan_str = input("Elija el plan a consultar (1991 / 2003 / 2024): ")
    while not es_entero(plan_str) or (int(plan_str) != 1991 and int(plan_str) != 2003 and int(plan_str) != 2024):
        print("Error: Plan no válido. Debe ingresar 1991, 2003 o 2024.")
        plan_str = input("Elija el plan a consultar (1991 / 2003 / 2024): ")
    return int(plan_str)