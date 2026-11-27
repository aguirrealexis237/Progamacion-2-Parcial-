# ===================================================
# entradas.py - Funciones de validación e ingreso de datos
# ===================================================

def limpiar_salto_linea(cadena: str) -> str:
    """
    Elimina caracteres invisibles (salto de línea \n, \r, espacios y tabulaciones)
    recorriendo la cadena algorítmicamente.
    """
    cadena_limpia = ""
    for i in range(len(cadena)):
        if cadena[i] != '\n' and cadena[i] != '\r' and cadena[i] != ' ' and cadena[i] != '\t':
            cadena_limpia += cadena[i]
    return cadena_limpia


def es_entero(cadena: str) -> bool:
    """
    Verifica si una cadena contiene únicamente dígitos numéricos algorítmicamente.
    Retorna True si es un entero válido (evitando que int() rompa el programa).
    """
    cadena = limpiar_salto_linea(cadena)
    if len(cadena) == 0:
        return False
    
    for i in range(len(cadena)):
        if cadena[i] < '0' or cadena[i] > '9':
            return False
    return True


def pedir_nota_validada(mensaje: str) -> int:
    """
    Solicita una nota mediante bucle while hasta que el valor ingresado sea
    un número entero entre 1 y 10.
    """
    entrada = input(mensaje)
    while not es_entero(entrada) or not (1 <= int(entrada) <= 10):
        print("Error: Ingrese una nota válida (número entero entre 1 y 10).")
        entrada = input(mensaje)
    return int(entrada)


def cargar_matriz_manual(cant_alumnos: int = 7, cant_trimestres: int = 3) -> list:
    """
    Solicita en forma secuencial las notas de los 7 alumnos para los 3 trimestres.
    """
    matriz = []
    print("\n--- CARGA MANUAL DE NOTAS ---")
    for i in range(cant_alumnos):
        print(f"\nAlumno #{i + 1}:")
        fila = []
        for j in range(cant_trimestres):
            nota = pedir_nota_validada(f"  Ingrese nota del Trimestre {j + 1} (1-10): ")
            fila.append(nota)
        matriz.append(fila)
    return matriz