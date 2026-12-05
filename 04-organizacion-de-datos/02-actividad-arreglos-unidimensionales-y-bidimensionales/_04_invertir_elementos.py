"""
Invertir elementos
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Desarrolla un programa que lea 6 números enteros desde el teclado, 
    los almacene en una lista y posteriormente invierta el orden de 
    los elementos. 
    Muestra la lista invertida en la consola.
"""

def solicitar_numero_entero() -> int:
    """Solicita un número entero y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input("Ingresa un número entero: "))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_lista_de_enteros() -> list[int]:
    """Solicita 6 números enteros y los devuelve en una lista en el orden de entrada."""
    return [solicitar_numero_entero() for _ in range(6)]

def invertir_order_de_lista(lista_numeros: list[int]) -> str:
    """Devuelve un mensaje con la lista original y una copia en orden inverso."""
    lista_invertida = lista_numeros.copy()
    lista_invertida.reverse()

    return f"\nLista original: {lista_numeros} \nLista invertida: {lista_invertida}"

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()

    # Proceso
    resultado = invertir_order_de_lista(lista_numeros)

    # Salida
    print(resultado)

if __name__ == "__main__":
    main()