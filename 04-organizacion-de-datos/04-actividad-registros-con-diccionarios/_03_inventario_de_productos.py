"""
Inventario de productos
Autor: Atl
Fecha: Diciembre, 2026
Descripción:
    Crea un diccionario que represente un inventario de productos, 
    donde cada clave sea el código del producto y el valor sea otro 
    diccionario con nombre, precio y stock. Calcula:
        El valor total del inventario.
        El producto más caro y el más barato.
        Los productos con stock bajo (menos de 5 unidades).
"""

type Producto = dict[str, str | int | float]
type Inventario = dict[str, Producto]

LIMITE_STOCK_BAJO = 5

INVENTARIO: Inventario = {
    "P001": {"nombre": "Laptop",             "precio": 12500.00, "stock": 8},
    "P002": {"nombre": "Mouse",              "precio": 250.00,   "stock": 40},
    "P003": {"nombre": "Teclado",            "precio": 600.00,   "stock": 3},
    "P004": {"nombre": "Monitor",            "precio": 3200.00,  "stock": 4},
    "P005": {"nombre": "Memoria USB",        "precio": 150.00,   "stock": 25},
    "P006": {"nombre": "Disco duro externo", "precio": 1450.00,  "stock": 12},
    "P007": {"nombre": "Audífonos",          "precio": 480.00,   "stock": 18},
    "P008": {"nombre": "Webcam",             "precio": 790.00,   "stock": 6},
    "P009": {"nombre": "Impresora",          "precio": 2850.00,  "stock": 5},
    "P010": {"nombre": "Router",             "precio": 920.00,   "stock": 10},
    "P011": {"nombre": "Cable HDMI",         "precio": 120.00,   "stock": 60},
    "P012": {"nombre": "Tablet",             "precio": 5400.00,  "stock": 7},
    "P013": {"nombre": "Bocina Bluetooth",   "precio": 680.00,   "stock": 15},
    "P014": {"nombre": "Cargador USB-C",     "precio": 220.00,   "stock": 35},
    "P015": {"nombre": "Soporte para laptop", "precio": 380.00,  "stock": 2},
    "P016": {"nombre": "Micrófono USB",      "precio": 1100.00,  "stock": 9},
    "P017": {"nombre": "Tarjeta SD 64 GB",   "precio": 180.00,   "stock": 45},
    "P018": {"nombre": "Hub USB",            "precio": 340.00,   "stock": 20},
    "P019": {"nombre": "Silla gamer",        "precio": 3900.00,  "stock": 1},
    "P020": {"nombre": "Mousepad",           "precio": 90.00,    "stock": 50},
}

 
def valor_total_inventario(inv: Inventario) -> float:
    """Suma precio * stock de todos los productos."""
    return sum(p["precio"] * p["stock"] for p in inv.values())


def producto_mas_caro(inv: Inventario) -> tuple[str, Producto]:
    """Devuelve el código y los datos del producto con el precio más alto."""
    return max(inv.items(), key=lambda item: item[1]["precio"])


def producto_mas_barato(inv: Inventario) -> tuple[str, Producto]:
    """Devuelve el código y los datos del producto con el precio más bajo."""
    return min(inv.items(), key=lambda item: item[1]["precio"])


def stock_bajo(inv: Inventario, limite: int = LIMITE_STOCK_BAJO) -> Inventario:
    """Devuelve un diccionario con los productos con stock menor al límite."""
    return {
        codigo: producto
        for codigo, producto in inv.items() 
        if producto["stock"] < limite
    }


def main() -> None:
    """Muestra el inventario, su valor total, los precios extremos y el stock bajo."""
    ancho_nombre = max(len(p["nombre"]) for p in INVENTARIO.values())

    print("\n=== INVENTARIO DE PRODUCTOS ===")
    for codigo, p in INVENTARIO.items():
        print(
            f"  {codigo} | {p['nombre']:<{ancho_nombre}} | "
            f"${p['precio']:>9,.2f} | Stock: {p['stock']}")

    print(f"\nValor total del inventario: ${valor_total_inventario(INVENTARIO):,.2f}")

    cod, prod = producto_mas_caro(INVENTARIO)
    print(f"Producto más caro  : {prod['nombre']} ({cod}) - ${prod['precio']:,.2f}")

    cod, prod = producto_mas_barato(INVENTARIO)
    print(f"Producto más barato: {prod['nombre']} ({cod}) - ${prod['precio']:,.2f}")

    print(f"\nProductos con stock bajo (menos de {LIMITE_STOCK_BAJO} unidades):")
    bajos = stock_bajo(INVENTARIO)
    if bajos:
        for cod, p in bajos.items():
            print(f"  {cod} | {p['nombre']} - quedan {p['stock']}")
    else:
        print("  Ninguno.")


if __name__ == "__main__":
    main()