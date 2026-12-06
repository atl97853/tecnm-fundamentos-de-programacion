"""
Ordenamiento burbuja ascendente
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Pide al usuario la cantidad de elementos, solicita cada número,
    almacénalos en una lista e implementa el método de ordenamiento
    burbuja para ordenarlos de forma ascendente.
    Muestra la lista ordenada.
"""

def solicitar_numero_entero(mensaje: str) -> int:
    """Solicita un número entero y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_lista_de_enteros() -> list[int]:
    """Solicita la cantidad de elementos y devuelve la lista de enteros ingresados."""
    cantidad = solicitar_numero_entero("Ingresa la cantidad de elementos de la lista: ")
    while cantidad < 0:
        cantidad = solicitar_numero_entero("Ingresa una cantidad de 0 o más: ")

    return [
        solicitar_numero_entero(f"Ingresa el número {posicion}: ")
        for posicion in range(1, cantidad + 1)
    ]

def ordenar_por_burbuja(lista_numeros: list[int]) -> list[int]:
    """Ordena la lista de menor a mayor y devuelve la misma lista."""
    longitud_lista = len(lista_numeros)

    for i in range(longitud_lista - 1):
        hubo_intercambio = False

        for j in range(longitud_lista - i - 1):
            if lista_numeros[j] > lista_numeros[j + 1]:
                lista_numeros[j], lista_numeros[j + 1] = lista_numeros[j + 1], lista_numeros[j]
                hubo_intercambio = True

        if not hubo_intercambio:
            break

    return lista_numeros

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()

    # Proceso
    lista_ordenada = ordenar_por_burbuja(lista_numeros)

    # Salida
    print(f"Lista ordenada: {lista_ordenada}")

if __name__ == "__main__":
    main()