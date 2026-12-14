"""
Programa: Integración de módulos
Autor: Atl
Fecha: Diciembre de 2026
Descripción:
    Integra los módulos matematicas y validaciones para realizar
    operaciones matemáticas y validaciones de datos, mostrando
    los valores de entrada y los resultados de cada función.
"""

import matematicas
import validaciones


def main() -> None:
    """Ejecuta las funciones de ambos módulos y muestra sus resultados."""

    # Proceso 1: Operaciones matemáticas
    radio = 5
    numero = 7

    print("=== OPERACIONES MATEMÁTICAS ===")

    print(f"\nRadio del círculo: {radio}")
    print(f"Área: {matematicas.area_circulo(radio):.2f}")
    print(f"Perímetro: {matematicas.perimetro_circulo(radio):.2f}")

    print(f"\nNúmero: {numero}")
    print(f"¿Es primo? {matematicas.es_primo(numero)}")
    print(f"Factorial: {matematicas.factorial(numero)}")

    # Proceso 2: Validaciones
    edad = 18
    texto = "Anita lava la tina"
    email = "atl@example.com"

    print("\n=== VALIDACIONES ===")

    print(f"\nEdad: {edad}")
    print(f"¿Puede votar? {validaciones.puede_votar(edad)}")

    print(f"\nTexto: {texto}")
    print(f"¿Es palíndromo? {validaciones.es_palindromo(texto)}")

    print(f"\nCorreo electrónico: {email}")
    print(f"¿Es válido? {validaciones.es_email_valido(email)}")


if __name__ == "__main__":
    main()