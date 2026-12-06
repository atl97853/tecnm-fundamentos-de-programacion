"""
Ordenamiento burbuja ascendente
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Modifica el archivo _01_ordenamiento_burbuja_ascendente.py para
    ordenar la lista de forma descendente. 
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

def ordenar_por_burbuja_descendente(lista_numeros: list[int]) -> list[int]:
    """Ordena la lista de mayor a menor y devuelve la misma lista."""
    longitud_lista = len(lista_numeros)

    for i in range(longitud_lista - 1):
        hubo_intercambio = False

        for j in range(longitud_lista - i - 1):
            # Para ordenar de mayor a menor, basta con cambiar > por <.
            # Por ejemplo, si dos elementos vecinos son [3, 7], se intercambian
            # porque 3 < 7 y quedan en el orden [7, 3], con el mayor primero.
            if lista_numeros[j] < lista_numeros[j + 1]:
                lista_numeros[j], lista_numeros[j + 1] = lista_numeros[j + 1], lista_numeros[j]
                hubo_intercambio = True

        if not hubo_intercambio:
            break

    return lista_numeros

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()

    # Proceso
    lista_ordenada = ordenar_por_burbuja_descendente(lista_numeros)

    # Salida
    print(f"Lista ordenada: {lista_ordenada}")

if __name__ == "__main__":
    main()