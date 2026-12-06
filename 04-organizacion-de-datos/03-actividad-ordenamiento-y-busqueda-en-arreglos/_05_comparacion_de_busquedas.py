"""
Comparación de búsquedas
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Genera una lista de 1000 números aleatorios ordenados.
    Busca un número con búsqueda lineal y con búsqueda binaria.
    Cuenta cuántas comparaciones realiza cada algoritmo y muestra los resultados.
    Explica en un comentario por qué la búsqueda binaria es más eficiente.
"""

import random

def solicitar_numero_entero(mensaje: str) -> int:
    """Solicita un número entero con el mensaje indicado
    y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_lista_numeros_aleatorios() -> list[int]:
    """Devuelve una lista ordenada de 1000 enteros aleatorios entre -100 y 100."""
    lista = [random.randint(-100, 100) for _ in range(1000)]
    lista.sort()
    return lista

def busqueda_lineal(lista_numeros: list[int], valor_buscado: int) -> int:
    """Devuelve la cantidad de comparaciones realizadas con el valor buscado."""
    comparaciones = 0

    for i in range(len(lista_numeros)):
        comparaciones += 1
        if lista_numeros[i] == valor_buscado:
            break

    return comparaciones

def busqueda_binaria(lista_numeros: list[int], valor_buscado: int) -> int:
    """Devuelve la cantidad de comparaciones realizadas con el valor buscado."""
    comparaciones = 0
    izquierda = 0
    derecha = len(lista_numeros) - 1

    # Como la lista está ordenada, cada intento fallido descarta la mitad
    # de los elementos restantes. En el peor caso, la búsqueda binaria
    # requiere O(log n) comparaciones y la búsqueda lineal requiere O(n).
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        comparaciones += 1 
        if lista_numeros[medio] == valor_buscado:
            break

        comparaciones += 1 
        if lista_numeros[medio] < valor_buscado: 
            izquierda = medio + 1 # buscar a la derecha
        else: 
            derecha = medio - 1 # buscar a la izquierda

    return comparaciones
    
def main() -> None:
    # Entrada
    lista_ordenada = crear_lista_numeros_aleatorios()
    numero_a_buscar = solicitar_numero_entero("Ingresa el número que deseas buscar: ")

    # Proceso
    comparaciones_lineal = busqueda_lineal(lista_ordenada, numero_a_buscar)
    comparaciones_binaria = busqueda_binaria(lista_ordenada, numero_a_buscar)

    # Salida
    print(f"Comparaciones de la búsqueda lineal: {comparaciones_lineal}")
    print(f"Comparaciones de la búsqueda binaria: {comparaciones_binaria}")

if __name__ == "__main__":
    main()