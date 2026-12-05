"""
Suma de matrices (bidimensional)
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Desarrolla un programa que lea dos matrices de 2×2 (4 números cada una),
    las almacene en listas de listas y calcule la suma de ambas matrices.
    Muestra la matriz resultante en la consola.
"""

def solicitar_numero_entero(mensaje: str) -> int:
    """Solicita un número entero con el mensaje indicado 
    y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_matriz_2_x_2() -> list[list[int]]:
    """Solicita cuatro números por filas y los devuelve en una matriz de 2x2."""
    matriz = []
    for i in range(2): # row
        fila = []
        for j in range(2): # column
            valor = solicitar_numero_entero(f"Elemento [{i}][{j}]: ")
            fila.append(valor)

        matriz.append(fila)

    return matriz

def sumar_matrices(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    """Devuelve una nueva matriz al sumar los elementos correspondientes de A y B."""
    filas = len(A)
    columnas = len(A[0])
    resultado = [[0] * columnas for _ in range(filas)]

    for i in range(filas):
        for j in range(columnas):
            resultado[i][j] = A[i][j] + B[i][j]

    return resultado

def print_matriz(matriz: list[list[int]]) -> None:
    """Muestra la matriz resultante en la consola."""
    print("Matriz resultante: ")

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(matriz[i][j], end=" ")
        print(" ")

def main() -> None:
    # Entrada
    print("Ingresa los elementos de la matriz A.")
    matriz_a = crear_matriz_2_x_2()

    print("Ingresa los elementos de la matriz B.")
    matriz_b = crear_matriz_2_x_2()

    # Proceso
    resultado = sumar_matrices(matriz_a, matriz_b)

    # Salida
    print_matriz(resultado)

if __name__ == "__main__":
    main()