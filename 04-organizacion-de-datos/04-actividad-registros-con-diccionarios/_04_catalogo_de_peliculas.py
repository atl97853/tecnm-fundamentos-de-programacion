"""
Catálogo de películas
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Crea una lista de diccionarios que represente un catálogo de 
    películas (título, director, año, género, duración). 
    Implementa funciones para:
        Filtrar por género.
        Filtrar por año (películas después de cierto año).
        Ordenar por duración (ascendente y descendente).
        Calcular la duración promedio.
"""


PELICULAS = [
    {"titulo": "Inception",      "director": "Christopher Nolan", "año": 2010, "genero": "Ciencia ficción", "duracion": 148},
    {"titulo": "Parasite",       "director": "Bong Joon-ho",      "año": 2019, "genero": "Drama",           "duracion": 132},
    {"titulo": "Arrival",        "director": "Denis Villeneuve",  "año": 2016, "genero": "Ciencia ficción", "duracion": 116},
    {"titulo": "Whiplash",       "director": "Damien Chazelle",   "año": 2014, "genero": "Drama",           "duracion": 106},
    {"titulo": "Dune: Part Two", "director": "Denis Villeneuve",  "año": 2024, "genero": "Ciencia ficción", "duracion": 166},
]


def filtrar_por_genero(catalogo, genero):
    genero = genero.strip().lower()
    return [p for p in catalogo if p["genero"].lower() == genero]


def filtrar_por_año(catalogo, año):
    """Películas estrenadas después del año indicado."""
    return [p for p in catalogo if p["año"] > año]


def ordenar_por_duracion(catalogo, descendente=False):
    return sorted(catalogo, key=lambda p: p["duracion"], reverse=descendente)


def duracion_promedio(catalogo):
    if not catalogo:
        return 0
    return sum(p["duracion"] for p in catalogo) / len(catalogo)


def mostrar_peliculas(lista):
    if not lista:
        print("  Sin resultados.")
        return
    for p in lista:
        print(f"  {p['titulo']:<24} | {p['director']:<24} | {p['año']} | "
              f"{p['genero']:<16} | {p['duracion']} min")    


def main() -> None:
    print("\n=== CATÁLOGO DE PELÍCULAS ===")
    print("\nCatálogo completo:")
    mostrar_peliculas(PELICULAS)

    print("\nFiltrar por género (Ciencia ficción):")
    mostrar_peliculas(filtrar_por_genero(PELICULAS, "Ciencia ficción"))

    print("\nPelículas después de 2005:")
    mostrar_peliculas(filtrar_por_año(PELICULAS, 2005))

    print("\nOrdenadas por duración (ascendente):")
    mostrar_peliculas(ordenar_por_duracion(PELICULAS))

    print("\nOrdenadas por duración (descendente):")
    mostrar_peliculas(ordenar_por_duracion(PELICULAS, descendente=True))

    print(f"\nDuración promedio: {duracion_promedio(PELICULAS):.1f} minutos")


if __name__ == "__main__":
    main()