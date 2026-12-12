"""
Ficha de estudiante
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Crea un programa que solicite al usuario los datos de un estudiante 
    (nombre, edad, carrera, promedio) y los almacene en un diccionario. 
    Luego muestra la ficha formateada.
"""

import math


def solicitar_numero(mensaje: str, tipo=float, minimo=None, maximo=None) -> int | float:
    """Muestra mensaje y solicita al usuario un número, opcionalmente dentro de un rango."""
    while True:
        try:
            valor = tipo(input(mensaje))
        except ValueError:
            print("Error: ingresa un número válido.")
            continue
        if not math.isfinite(valor):
            print("Error: ingresa un valor válido.")
            continue
        if minimo is not None and valor < minimo:
            print(f"Error: el valor debe ser mayor o igual a {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"Error: el valor debe ser menor o igual a {maximo}.")
            continue
        return valor


def solicitar_texto(mensaje: str) -> str:
    """Muestra mensaje y solicita al usuario un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: este campo no puede estar vacío.")

def imprimir_titulo(titulo: str) -> None:
    """Imprime un título centrado entre líneas de '='."""
    print(f" {titulo} ".center(36, "="))


def solicitar_datos_estudiante() -> dict[str, str | int | float]:
    """Solicita los datos de un estudiante y los devuelve en un diccionario."""
    imprimir_titulo("Registro de estudiante")
    return {
        "nombre": solicitar_texto("Nombre: "),
        "edad": solicitar_numero("Edad: ", int, 0, 120),
        "carrera": solicitar_texto("Carrera: "),
        "promedio": solicitar_numero("Promedio (0-100): ", float, 0, 100),
    }


def mostrar_datos_estudiante(estudiante: dict[str, str | int | float]) -> None:
    """Muestra en pantalla la ficha de un estudiante."""
    print()
    imprimir_titulo("Ficha de estudiante")
    for key, value in estudiante.items():
        print(f"{key.capitalize()}: {value}")


def main() -> None:
    # Entrada y proceso:
    datos = solicitar_datos_estudiante()

    # Salida
    mostrar_datos_estudiante(datos)


if __name__ == "__main__":
    main()