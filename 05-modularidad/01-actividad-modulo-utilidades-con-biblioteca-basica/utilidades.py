"""
Módulo: Utilidades de fechas y cadenas de texto
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Proporciona un conjunto de funciones reutilizables para la
    manipulación de fechas y cadenas de texto mediante el uso de
    la biblioteca estándar de Python.

    Las operaciones disponibles incluyen:
        - Calcular la fecha correspondiente a una semana después.
        - Calcular la fecha correspondiente a un mes antes.
        - Comparar la longitud y la igualdad de dos cadenas.
        - Contar las apariciones de una palabra en un texto.
        - Convertir un nombre completo a mayúsculas.
"""

import calendar
import re
from datetime import date, timedelta


def fecha_semana_despues(fecha_str: str) -> str:
    """Calcula la fecha correspondiente a una semana después.

    Args:
        fecha_str: Fecha inicial en formato YYYY-MM-DD.

    Returns:
        Fecha siete días después en formato YYYY-MM-DD.

    Raises:
        ValueError: Si la fecha proporcionada no es válida.
        OverflowError: Si el resultado excede la fecha máxima admitida.
    """
    fecha = date.fromisoformat(fecha_str)
    nueva_fecha = fecha + timedelta(weeks=1)

    return nueva_fecha.isoformat()


def fecha_mes_antes(fecha_str: str) -> str:
    """Calcula la fecha correspondiente a un mes antes.

    Si el día original no existe en el mes anterior, utiliza el último
    día disponible de dicho mes, considerando los años bisiestos.

    Args:
        fecha_str: Fecha inicial en formato YYYY-MM-DD.

    Returns:
        Fecha de un mes antes en formato YYYY-MM-DD.

    Raises:
        ValueError: Si la fecha proporcionada no es válida o el resultado
            es anterior a la fecha mínima admitida.
    """
    fecha = date.fromisoformat(fecha_str)

    año = fecha.year
    mes = fecha.month - 1

    if mes == 0:
        mes = 12
        año -= 1

    ultimo_dia = calendar.monthrange(año, mes)[1]
    dia = min(fecha.day, ultimo_dia)

    return date(año, mes, dia).isoformat()


def comparar_cadenas(cad1, cad2):
    pass


def contar_palabra(texto, palabra):
    pass


def nombre_mayusculas(nombre):
    pass