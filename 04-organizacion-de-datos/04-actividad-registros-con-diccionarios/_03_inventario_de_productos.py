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
INVENTARIO = {
    "P001": {"nombre": "Laptop",   "precio": 12500.00, "stock": 8},
    "P002": {"nombre": "Mouse",    "precio": 250.00,   "stock": 40},
    "P003": {"nombre": "Teclado",  "precio": 600.00,   "stock": 3},
    "P004": {"nombre": "Monitor",  "precio": 3200.00,  "stock": 4},
    "P005": {"nombre": "Memoria USB", "precio": 150.00, "stock": 25},
}

def valor_total_inventario(inv):
    """Suma precio * stock de todos los productos."""
    return sum(p["precio"] * p["stock"] for p in inv.values())

def producto_mas_caro(inv):
    codigo = max(inv, key=lambda c: inv[c]["precio"])
    return codigo, inv[codigo]

def producto_mas_barato(inv):
    codigo = min(inv, key=lambda c: inv[c]["precio"])
    return codigo, inv[codigo]

def stock_bajo(inv, limite=5):
    """Devuelve un diccionario con los productos con stock menor al límite."""
    return {c: p for c, p in inv.items() if p["stock"] < limite}

def main() -> None:
    print("\n=== INVENTARIO DE PRODUCTOS ===")
    for codigo, p in INVENTARIO.items():
        print(f"  {codigo} | {p['nombre']:<12} | ${p['precio']:>9,.2f} | Stock: {p['stock']}")

    print(f"\nValor total del inventario: ${valor_total_inventario(INVENTARIO):,.2f}")

    cod, prod = producto_mas_caro(INVENTARIO)
    print(f"Producto más caro  : {prod['nombre']} ({cod}) - ${prod['precio']:,.2f}")

    cod, prod = producto_mas_barato(INVENTARIO)
    print(f"Producto más barato: {prod['nombre']} ({cod}) - ${prod['precio']:,.2f}")

    print("\nProductos con stock bajo (menos de 5 unidades):")
    bajos = stock_bajo(INVENTARIO)
    if bajos:
        for cod, p in bajos.items():
            print(f"  {cod} | {p['nombre']} - quedan {p['stock']}")
    else:
        print("  Ninguno.")

if __name__ == "__main__":
    main()