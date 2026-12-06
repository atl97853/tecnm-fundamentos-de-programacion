"""
Búsqueda binaria
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Ordena una lista de números (puedes usar sort()) y solicita un número
    a buscar. Implementa la búsqueda binaria para encontrar el número.
    Muestra la posición si se encuentra, o un mensaje si no está.
"""

def solicitar_numero_entero(mensaje: str) -> int:
    """Solicita un número entero con el mensaje indicado
    y repite la pregunta si la entrada es inválida."""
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

def busqueda_binaria(lista_numeros: list[int], valor_buscado: int) -> int:
    """Busca en una lista ordenada de menor a mayor y devuelve un índice
    donde aparece el valor buscado, o -1 si no se encuentra."""
    izquierda = 0
    derecha = len(lista_numeros) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if lista_numeros[medio] == valor_buscado:
            return medio

        if lista_numeros[medio] < valor_buscado: 
            izquierda = medio + 1 # buscar a la derecha
        else: 
            derecha = medio - 1 # buscar a la izquierda

    return -1

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()
    numero_a_buscar = solicitar_numero_entero("Ingresa el número que deseas buscar: ")

    # Proceso
    lista_numeros.sort()
    indice_busqueda = busqueda_binaria(lista_numeros, numero_a_buscar)

    # Salida
    print(f"Lista ordenada: {lista_numeros}")
    
    if indice_busqueda != -1:
        print(f"El número {numero_a_buscar} está en el índice {indice_busqueda}.")
    else:
        print(f"El número {numero_a_buscar} no está en la lista.")

if __name__ == "__main__":
    main()