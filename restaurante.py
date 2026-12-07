# ============================================================
# PROBLEMA 2: Promoción en restaurante
# Curso: Fundamentos de Programación - UNAD
# Fase 5 - Evaluación Final POA
# ============================================================

# ---------- 1. MATRIZ DE PRODUCTOS ----------
# Formato: [Nombre, Categoría, Precio base]
menu = [
    ["Hamburguesa Clásica", "Comidas",   18000],
    ["Pizza Margarita",     "Comidas",   25000],
    ["Ensalada César",      "Comidas",   15000],
    ["Jugo Natural",        "Bebidas",    8000],
    ["Limonada",            "Bebidas",   12000],
    ["Helado de Vainilla",  "Postres",   10000],
    ["Torta de Chocolate",  "Postres",   14000],
]

# ---------- 2. PARÁMETROS DE LA PROMOCIÓN ----------
CATEGORIA_OBJETIVO = "Comidas"   # Categoría con descuento
UMBRAL_PRECIO = 15000            # Precio base mínimo para aplicar
DESCUENTO = 0.15                 # 15% de descuento


# ---------- 3. FUNCIÓN: calcular_precio_final ----------
def calcular_precio_final(precio_base, categoria):
    """
    Calcula el precio final de un producto.
    Aplica 15% de descuento si:
      - La categoría es la objetivo Y
      - El precio base es mayor al umbral
    Si no, devuelve el precio base.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)
    else:
        return precio_base


# ---------- 4. PROGRAMA PRINCIPAL ----------
def main():
    print("=" * 60)
    print("   MENÚ DEL RESTAURANTE - PROMOCIÓN 15% EN COMIDAS")
    print("=" * 60)
    print(f"Categoría objetivo : {CATEGORIA_OBJETIVO}")
    print(f"Umbral de precio   : ${UMBRAL_PRECIO:,}")
    print(f"Descuento aplicado : {int(DESCUENTO * 100)}%")
    print("=" * 60)
    print(f"{'Producto':<22}{'Precio base':>15}{'Precio final':>15}")
    print("-" * 60)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(precio_base, categoria)

        print(f"{nombre:<22}${precio_base:>14,}${precio_final:>14,.0f}")

    print("=" * 60)
    print("Promoción aplicada correctamente ✅")

main()