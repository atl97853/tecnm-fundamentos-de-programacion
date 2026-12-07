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

def agregar_contacto(agenda, nombre, telefono, email):
    """Agrega un contacto (diccionario) a la agenda."""
    contacto = {"nombre": nombre, "telefono": telefono, "email": email}
    agenda.append(contacto)
    return contacto

def buscar_contacto(agenda, nombre):
    """Devuelve la lista de contactos cuyo nombre contiene el texto buscado."""
    nombre = nombre.strip().lower()
    return [c for c in agenda if nombre in c["nombre"].lower()]

def eliminar_contacto(agenda, nombre):
    """Elimina el primer contacto con ese nombre exacto. Devuelve True si lo eliminó."""
    nombre = nombre.strip().lower()
    for i, contacto in enumerate(agenda):
        if contacto["nombre"].lower() == nombre:
            del agenda[i]
            return True
    return False

def listar_contactos(agenda):
    """Imprime todos los contactos de la agenda."""
    if not agenda:
        print("  La agenda está vacía.")
        return
    for i, c in enumerate(agenda, start=1):
        print(f"  {i}. {c['nombre']} | Tel: {c['telefono']} | Email: {c['email']}")

def main() -> None:
    agenda = []
    while True:
        print("\n=== AGENDA DE CONTACTOS ===")
        print("1. Agregar contacto")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Listar contactos")
        print("0. Volver al menú principal")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            nombre = input("Nombre: ").strip()
            telefono = input("Teléfono: ").strip()
            email = input("Email: ").strip()
            agregar_contacto(agenda, nombre, telefono, email)
            print("  Contacto agregado.")
        elif opcion == "2":
            resultados = buscar_contacto(agenda, input("Nombre a buscar: "))
            if resultados:
                for c in resultados:
                    print(f"  {c['nombre']} | Tel: {c['telefono']} | Email: {c['email']}")
            else:
                print("  No se encontraron contactos.")
        elif opcion == "3":
            if eliminar_contacto(agenda, input("Nombre a eliminar: ")):
                print("  Contacto eliminado.")
            else:
                print("  No existe un contacto con ese nombre.")
        elif opcion == "4":
            listar_contactos(agenda)
        elif opcion == "0":
            break
        else:
            print("  Opción no válida.")

if __name__ == "__main__":
    main()