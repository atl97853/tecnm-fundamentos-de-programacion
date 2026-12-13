"""
Agenda de contactos
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Crea una lista de diccionarios que represente una agenda de 
    contactos (nombre, teléfono, email). 
    Implementa funciones para:
        Agregar un contacto.
        Buscar un contacto por nombre.
        Eliminar un contacto.
        Listar todos los contactos.
"""

type Contacto = dict[str, str]


def solicitar_texto(mensaje: str) -> str:
    """Muestra mensaje y solicita al usuario un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: este campo no puede estar vacío.")


def formatear_contacto(contacto: Contacto) -> str:
    """Devuelve un contacto como texto en una sola línea."""
    return f"{contacto['nombre']} | Tel: {contacto['telefono']} | Email: {contacto['email']}"


def agregar_contacto(agenda: list[Contacto]) -> None:
    """Solicita los datos de un contacto y lo agrega a la agenda."""
    contacto = {
        "nombre": solicitar_texto("Nombre: "),
        "telefono": solicitar_texto("Teléfono: "),
        "email": solicitar_texto("Email: "),
    }
    agenda.append(contacto)
    print("Contacto agregado.")


def buscar_contacto(agenda: list[Contacto], nombre: str) -> None:
    """Muestra los contactos cuyo nombre contiene el texto buscado, o avisa si no hay ninguno."""
    nombre = nombre.lower()
    resultados = [
        contacto for contacto in agenda if nombre in contacto["nombre"].lower()
    ]
    if resultados:
        for contacto in resultados:
            print(formatear_contacto(contacto))
    else:
        print("No se encontraron contactos.")


def eliminar_contacto(agenda: list[Contacto], nombre: str) -> None:
    """Elimina el primer contacto con ese nombre exacto y muestra el resultado."""
    for i, contacto in enumerate(agenda):
        if contacto["nombre"].lower() == nombre.lower():
            del agenda[i]
            print("Contacto eliminado.")
            break
    else:
        print("No existe un contacto con ese nombre.")


def listar_contactos(agenda: list[Contacto]) -> None:
    """Muestra los contactos numerados, o avisa si la agenda está vacía."""
    if not agenda:
        print("La agenda está vacía.")
        return
    for i, contacto in enumerate(agenda, start=1):
        print(f"{i}. {formatear_contacto(contacto)}")


def main() -> None:
    """Muestra el menú de la agenda y ejecuta la opción elegida."""
    agenda: list[Contacto] = []
    while True:
        print("\n=== AGENDA DE CONTACTOS ===")
        print("1. Agregar contacto")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Listar contactos")
        print("0. Salir")
        opcion = solicitar_texto("Elige una opción: ")

        match opcion:
            case "1":
                agregar_contacto(agenda)
            case "2":
                buscar_contacto(agenda, solicitar_texto("Nombre a buscar: "))
            case "3":
                eliminar_contacto(agenda, solicitar_texto("Nombre a eliminar: "))
            case "4":
                listar_contactos(agenda)
            case "0":
                break
            case _:
                print("Opción no válida.")


if __name__ == "__main__":
    main()