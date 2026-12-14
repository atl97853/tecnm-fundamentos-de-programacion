"""Procesa fechas y texto y muestra cada resultado de inmediato.

Autor: Atl
Fecha: Diciembre de 2026
"""

import utilidades


def main() -> None:
    """Repite las operaciones hasta que el usuario escriba «salir»."""
    print("Escribe «salir» en cualquier momento para terminar.")

    while True:
        fecha = input("\nFecha (YYYY-MM-DD): ").strip()
        if fecha.casefold() == "salir":
            break

        try:
            print("Una semana después:", utilidades.fecha_semana_despues(fecha))
            print("Un mes antes:", utilidades.fecha_mes_antes(fecha))
        except (ValueError, OverflowError):
            print("Fecha inválida o fuera de rango. Intenta de nuevo.")
            continue

        cad1 = input("\nPrimera cadena: ")
        if cad1.strip().casefold() == "salir":
            break
        cad2 = input("Segunda cadena: ")
        if cad2.strip().casefold() == "salir":
            break

        misma_longitud, iguales, sin_mayusculas = utilidades.comparar_cadenas(cad1, cad2)
        print("Misma longitud:", "Sí" if misma_longitud else "No")
        print("Cadenas idénticas:", "Sí" if iguales else "No")
        print("Iguales sin distinguir mayúsculas:", "Sí" if sin_mayusculas else "No")

        texto = input("\nTexto para contar sus palabras: ")
        if texto.strip().casefold() == "salir":
            break
        palabra = input("Palabra que deseas contar dentro del texto: ").strip()
        if palabra.casefold() == "salir":
            break

        print(f"Apariciones de «{palabra}»:", utilidades.contar_palabra(texto, palabra))

        nombre = input("\nNombre completo: ").strip()
        if nombre.casefold() == "salir":
            break

        print("Nombre en mayúsculas:", utilidades.nombre_mayusculas(nombre))

    print("Hasta luego.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado.")