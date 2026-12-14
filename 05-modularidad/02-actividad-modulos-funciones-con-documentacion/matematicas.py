"""
Módulo: Utilidades matemáticas
Autor: Atl
Fecha: Diciembre de 2026

Descripción:
    Proporciona funciones reutilizables para calcular el área y el
    perímetro de un círculo, determinar si un número es primo y
    calcular el factorial de un número entero no negativo.
"""

PI = 3.141592653589793


def area_circulo(radio: float) -> float:
    """Devuelve el área de un círculo dado su radio."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")

    return PI * radio**2


def perimetro_circulo(radio: float) -> float:
    """Devuelve el perímetro de un círculo dado su radio."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")

    return 2 * PI * radio


def es_primo(n: int) -> bool:
    """Determina si un número entero es primo."""
    if n < 2:
        return False

    return all(n % divisor != 0 for divisor in range(2, int(n**0.5) + 1))


def factorial(n: int) -> int:
    """Calcula recursivamente el factorial de un entero no negativo."""
    if n < 0:
        raise ValueError("El factorial no está definido para enteros negativos.")

    if n == 0:
        return 1

    return n * factorial(n - 1)