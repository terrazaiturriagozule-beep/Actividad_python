# ==========================================
# MÓDULO DE PRODUCTOS
# ==========================================

# Lista de productos de ropa
productos = [

    {"nombre": "Camiseta Oversize", "precio": 80000},
    {"nombre": "Jeans Skinny", "precio": 120000},
    {"nombre": "Chaqueta Denim", "precio": 180000},
    {"nombre": "Sudadera Hoodie", "precio": 150000}

]


# Función para mostrar productos
def ver_productos():

    print("\n--- PRODUCTOS DISPONIBLES ---")

    for i, producto in enumerate(productos):

        print(
            f"{i+1}. {producto['nombre']} - ${producto['precio']}"
        )