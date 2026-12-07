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
    {"titulo": "El Padrino",           "director": "Francis Ford Coppola", "anio": 1972, "genero": "Drama",           "duracion": 175},
    {"titulo": "Matrix",               "director": "Lana y Lilly Wachowski", "anio": 1999, "genero": "Ciencia ficción", "duracion": 136},
    {"titulo": "El laberinto del fauno", "director": "Guillermo del Toro", "anio": 2006, "genero": "Fantasía",        "duracion": 118},
    {"titulo": "Interestelar",         "director": "Christopher Nolan",    "anio": 2014, "genero": "Ciencia ficción", "duracion": 169},
    {"titulo": "Coco",                 "director": "Lee Unkrich",          "anio": 2017, "genero": "Animación",       "duracion": 105},
    {"titulo": "Parásitos",            "director": "Bong Joon-ho",         "anio": 2019, "genero": "Drama",           "duracion": 132},
]

def filtrar_por_genero(catalogo, genero):
    genero = genero.strip().lower()
    return [p for p in catalogo if p["genero"].lower() == genero]

def filtrar_por_anio(catalogo, anio):
    """Películas estrenadas después del año indicado."""
    return [p for p in catalogo if p["anio"] > anio]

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
        print(f"  {p['titulo']:<24} | {p['director']:<24} | {p['anio']} | "
              f"{p['genero']:<16} | {p['duracion']} min")    

def main() -> None:
    print("\n=== CATÁLOGO DE PELÍCULAS ===")
    print("\nCatálogo completo:")
    mostrar_peliculas(PELICULAS)

    print("\nFiltrar por género (Ciencia ficción):")
    mostrar_peliculas(filtrar_por_genero(PELICULAS, "Ciencia ficción"))

    print("\nPelículas después de 2005:")
    mostrar_peliculas(filtrar_por_anio(PELICULAS, 2005))

    print("\nOrdenadas por duración (ascendente):")
    mostrar_peliculas(ordenar_por_duracion(PELICULAS))

    print("\nOrdenadas por duración (descendente):")
    mostrar_peliculas(ordenar_por_duracion(PELICULAS, descendente=True))

    print(f"\nDuración promedio: {duracion_promedio(PELICULAS):.1f} minutos")

if __name__ == "__main__":
    main()