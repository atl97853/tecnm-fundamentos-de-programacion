"""
Suma de elementos
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Desarrolla un programa que lea 5 números enteros desde el teclado,
    los almacene en una lista y calcule la suma total de sus elementos.
    Muestra el resultado en la consola.
"""

def solicitar_numero_entero() -> int:
    """Solicita un número entero y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input("Ingresa un número entero: "))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_lista_de_enteros() -> list[int]:
    """Solicita 5 números enteros y los devuelve en una lista en el orden de entrada."""
    return [solicitar_numero_entero() for _ in range(5)]

def sumar_elementos_de_lista(lista_numeros: list[int]) -> str:
    """Devuelve un mensaje con la suma de los elementos de la lista."""
    return f"La suma de los elementos de la lista: {lista_numeros} es {sum(lista_numeros)}."

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()

    # Proceso
    resultado = sumar_elementos_de_lista(lista_numeros)

    # Salida
    print(resultado)

if __name__ == "__main__":
    main()