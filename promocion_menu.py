"""Problema 2. Promoción del menú de un restaurante.

Trabajo de MARYI LICETH GOMEZ ORTIZ.
"""

from decimal import Decimal, ROUND_HALF_UP


CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PROMOCION = Decimal("25000.00")
DESCUENTO = Decimal("0.15")
CENTAVO = Decimal("0.01")

# Cada fila contiene el nombre, la categoría y el precio base en COP.
MENU = [
    ["Hamburguesa artesanal", "Platos fuertes", Decimal("32000.00")],
    ["Pasta al pesto", "Platos fuertes", Decimal("25000.00")],
    ["Arroz con pollo", "Platos fuertes", Decimal("22000.00")],
    ["Tabla de quesos", "Entradas", Decimal("30000.00")],
    ["Torta de chocolate", "Postres", Decimal("14000.00")],
    ["Limonada natural", "Bebidas", Decimal("8000.00")],
]


def calcular_precio_final(categoria, precio_base):
    """Aplica el descuento si la categoría coincide y el precio supera el umbral."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PROMOCION:
        precio_con_descuento = precio_base * (1 - DESCUENTO)
        return precio_con_descuento.quantize(CENTAVO, rounding=ROUND_HALF_UP)
    return precio_base


def mostrar_menu():
    """Muestra el nombre y los precios base y final de cada producto."""
    print("Menú del restaurante (COP)")
    print(f"{'Producto':<25} {'Precio base':>14} {'Precio final':>14}")
    for nombre, categoria, precio_base in MENU:
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<25} {precio_base:>14,.2f} {precio_final:>14,.2f}")


if __name__ == "__main__":
    mostrar_menu()
