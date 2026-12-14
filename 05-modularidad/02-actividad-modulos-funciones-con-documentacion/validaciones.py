"""
Módulo: Validaciones
Autor: Atl
Fecha: Diciembre de 2026

Descripción:
    Proporciona funciones reutilizables para verificar la edad
    mínima para votar, identificar palíndromos y validar el
    formato básico de una dirección de correo electrónico.
"""

EDAD_MINIMA_PARA_VOTAR = 18


def puede_votar(edad: int) -> bool:
    """Determina si la persona cumple con la edad mínima para votar."""
    return edad >= EDAD_MINIMA_PARA_VOTAR


def es_palindromo(texto: str) -> bool:
    """Determina si un texto es palíndromo ignorando espacios y mayúsculas."""
    texto_normalizado = "".join(texto.casefold().split())

    return texto_normalizado == texto_normalizado[::-1]


def es_email_valido(email: str) -> bool:
    """Verifica si una dirección de correo electrónico tiene un formato básico válido."""
    if email.count("@") != 1 or any(caracter.isspace() for caracter in email):
        return False

    usuario, dominio = email.split("@")

    if not usuario or not dominio:
        return False

    if usuario.startswith(".") or usuario.endswith(".") or ".." in usuario:
        return False

    partes_dominio = dominio.split(".")

    return (
        all(caracter.isalnum() or caracter in "._%+-" for caracter in usuario)
        and len(partes_dominio) >= 2
        and all(
            parte
            and not parte.startswith("-")
            and not parte.endswith("-")
            and all(c.isalnum() or c == "-" for c in parte)
            for parte in partes_dominio
        )
        and partes_dominio[-1].isalpha()
        and len(partes_dominio[-1]) >= 2
    )