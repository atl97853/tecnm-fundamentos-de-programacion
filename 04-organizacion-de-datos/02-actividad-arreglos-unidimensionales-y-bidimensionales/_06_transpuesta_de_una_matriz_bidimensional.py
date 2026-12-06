"""
Transpuesta de una matriz (bidimensional)
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Desarrolla un programa que lea una matriz de 3×3 (9 números),
    la almacene en una lista de listas y calcule su transpuesta
    (intercambiar filas por columnas).
    Muestra la matriz original y la transpuesta.
"""

def solicitar_numero_entero(mensaje: str) -> int:
    """Solicita un número entero con el mensaje indicado 
    y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_matriz_3_x_3() -> list[list[int]]:
    """Solicita nueve números por filas y los devuelve en una matriz de 3x3."""
    matriz = []
    for i in range(3): # row
        fila = []
        for j in range(3): # column
            valor = solicitar_numero_entero(f"Elemento [{i}][{j}]: ")
            fila.append(valor)

        matriz.append(fila)

    return matriz

def transponer_matriz(matriz: list[list[int]]) -> list[list[int]]:
    """Devuelve una nueva matriz con las filas y columnas intercambiadas."""
    filas = len(matriz)
    columnas = len(matriz[0])
    resultado = [[0] * filas for _ in range(columnas)]

    for i in range(filas):
        for j in range(columnas):
            resultado[j][i] = matriz[i][j]

    return resultado

def print_matriz(matriz: list[list[int]]) -> None:
    """Muestra la matriz resultante en la consola."""
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(matriz[i][j], end=" ")
        print(" ")

def main() -> None:
    # Entrada
    matriz = crear_matriz_3_x_3()

    # Proceso
    matriz_transpuesta = transponer_matriz(matriz)

    # Salida
    print("Matriz original: ")
    print_matriz(matriz)

    print("Matriz transpuesta: ")
    print_matriz(matriz_transpuesta)

if __name__ == "__main__":
    main()