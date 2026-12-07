"""
Ficha de estudiante
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Crea un programa que solicite al usuario los datos de un estudiante 
    (nombre, edad, carrera, promedio) y los almacene en un diccionario. 
    Luego muestra la ficha formateada.
"""
def pedir_numero(mensaje, tipo=float, minimo=None, maximo=None):
    """Pide un número al usuario y repite hasta que sea válido."""
    while True:
        try:
            valor = tipo(input(mensaje))
        except ValueError:
            print("  Valor no válido, intenta de nuevo.")
            continue
        if minimo is not None and valor < minimo:
            print(f"  El valor debe ser mayor o igual a {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"  El valor debe ser menor o igual a {maximo}.")
            continue
        return valor

def main() -> None:
    # Entrada y proceso
    print("\n=== FICHA DE ESTUDIANTE ===")
    estudiante = {
        "nombre": input("Nombre: ").strip(),
        "edad": pedir_numero("Edad: ", int, 0, 120),
        "carrera": input("Carrera: ").strip(),
        "promedio": pedir_numero("Promedio (0-100): ", float, 0, 100),
    }

    # Salida
    print("\n" + "=" * 32)
    print("        FICHA DE ESTUDIANTE")
    print("=" * 32)
    print(f"Nombre   : {estudiante['nombre']}")
    print(f"Edad     : {estudiante['edad']} años")
    print(f"Carrera  : {estudiante['carrera']}")
    print(f"Promedio : {estudiante['promedio']:.2f}")
    print("=" * 32)

if __name__ == "__main__":
    main()