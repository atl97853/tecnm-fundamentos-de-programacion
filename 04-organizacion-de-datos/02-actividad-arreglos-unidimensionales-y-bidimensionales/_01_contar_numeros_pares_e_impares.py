"""
Contar números pares e impares
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Desarrolla un programa que lea 10 números enteros desde el teclado,
    los almacene en una lista y cuente cuántos números son pares y
    cuántos son impares.
    Muestra los resultados en la consola.
"""

def solicitar_numero_entero() -> int:
    """Solicita un número entero y repite la pregunta si la entrada es inválida."""
    while True:
        try:
            return int(input("Ingresa un número entero: "))
        except ValueError:
            print("Escribe un número entero, por ejemplo, -3, 0 o 5.")

def crear_lista_de_enteros() -> list[int]:
    """Solicita 10 números enteros y los devuelve en una lista en el orden de entrada."""
    return [solicitar_numero_entero() for _ in range(10)]

def contar_pares_e_impares(lista_numeros: list[int]) -> str:
    """Devuelve un mensaje con la cantidad de números pares e impares."""
    pares = 0
    impares = 0

    for numero in lista_numeros:
        if numero % 2 == 0:
            pares += 1 
        else:
            impares += 1
            
    return f"Números pares: {pares}. Números impares: {impares}."

def main() -> None:
    # Entrada
    lista_numeros = crear_lista_de_enteros()

    # Proceso
    resultado = contar_pares_e_impares(lista_numeros)

    # Salida
    print(resultado)

if __name__ == "__main__":
    main()