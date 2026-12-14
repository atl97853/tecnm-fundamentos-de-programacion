"""
Módulo: Utilidades de fechas y cadenas de texto

Autor: Atl
Fecha: Diciembre, 2026

Descripción:
    Proporciona funciones reutilizables para realizar operaciones
    con fechas y cadenas de texto mediante la biblioteca estándar
    de Python.

    Funcionalidades:
        - Validar fechas en formato YYYY-MM-DD.
        - Calcular fechas posteriores y anteriores, considerando
          la duración de los meses y los años bisiestos.
        - Comparar la longitud y la igualdad de dos cadenas, con
          y sin distinción entre mayúsculas y minúsculas.
        - Contar las apariciones de palabras completas en un texto.
        - Convertir nombres completos a mayúsculas.

    Las funciones son independientes de la interfaz de usuario y
    no realizan operaciones de entrada ni salida, lo que facilita
    su reutilización y la ejecución de pruebas unitarias.
"""

import calendar
import re
from datetime import date, timedelta
from unicodedata import normalize


def _parsear_fecha(fecha_str: str) -> date:
    """Valida el formato exacto YYYY-MM-DD y la fecha del calendario."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", fecha_str):
        raise ValueError("La fecha debe tener el formato YYYY-MM-DD.")

    try:
        return date.fromisoformat(fecha_str)
    except ValueError as error:
        raise ValueError("La fecha indicada no existe.") from error


def fecha_semana_despues(fecha_str: str) -> str:
    """Devuelve la fecha siete días después de la indicada.

    Raises:
        ValueError: Si la fecha no es válida o no cumple el formato YYYY-MM-DD.
        OverflowError: Si el resultado supera el año 9999.
    """
    fecha = _parsear_fecha(fecha_str)
    return (fecha + timedelta(weeks=1)).isoformat()


def fecha_mes_antes(fecha_str: str) -> str:
    """Devuelve el mismo día del mes anterior o su último día si no existe.

    Raises:
        ValueError: Si la fecha es inválida, no cumple el formato YYYY-MM-DD
            o el resultado es anterior al año 1.
    """
    fecha = _parsear_fecha(fecha_str)
    año = fecha.year
    mes = fecha.month - 1

    if mes == 0:
        mes = 12
        año -= 1

    if año == 0:
        raise ValueError("El mes anterior queda fuera del intervalo admitido.")

    ultimo_dia = calendar.monthrange(año, mes)[1]
    dia = min(fecha.day, ultimo_dia)
    return date(año, mes, dia).isoformat()


def comparar_cadenas(cad1: str, cad2: str) -> tuple[bool, bool, bool]:
    """Indica si coinciden en longitud, exactamente y al ignorar mayúsculas.

    Las tres comparaciones conservan los espacios y la puntuación originales.
    """
    misma_longitud = len(cad1) == len(cad2)
    son_iguales = cad1 == cad2
    iguales_sin_mayusculas = cad1.casefold() == cad2.casefold()

    return misma_longitud, son_iguales, iguales_sin_mayusculas


def contar_palabra(texto: str, palabra: str) -> int:
    """Cuenta palabras completas sin distinguir mayúsculas y minúsculas.

    Una palabra es una secuencia de caracteres alfanuméricos o guiones bajos.
    Los acentos se conservan. Una búsqueda vacía o de varias palabras da cero.
    """
    texto = normalize("NFC", texto).casefold()
    palabra = normalize("NFC", palabra).casefold()

    return sum(
        1
        for coincidencia in re.finditer(r"\w+", texto)
        if coincidencia.group() == palabra
    )


def nombre_mayusculas(nombre: str) -> str:
    """Convierte el nombre completo a mayúsculas y conserva los espacios."""
    return nombre.upper()