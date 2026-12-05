"""
Encontrar número mayor y menor
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Desarrolla un programa que lea 8 números enteros desde el teclado,
    los almacene en una lista y determine cuál es el número mayor y cuál
    es el número menor.
    Muestra ambos valores en la consola.
"""

def solicitar_numero_entero() -> int:
    """Solicita un número entero y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input("Ingresa un número entero: "))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_lista_de_enteros() -> list[int]:
    """Solicita 8 números enteros y los devuelve en una lista en el orden de entrada."""
    return [solicitar_numero_entero() for _ in range(8)]

def encontrar_mayor_y_menor(lista_numeros: list[int]) -> str:
    """Devuelve un mensaje con los valores máximo y mínimo de una lista de enteros no vacía."""
    mayor = max(lista_numeros)
    menor = min(lista_numeros)

    return f"Lista: {lista_numeros}. Número mayor: {mayor}. Número menor: {menor}."

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()

    # Proceso
    resultado = encontrar_mayor_y_menor(lista_numeros)

    # Salida
    print(resultado)

if __name__ == "__main__":
    main()