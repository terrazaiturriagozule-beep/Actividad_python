# ==========================================
# MÓDULO DE COMPRAS
# ==========================================

from productos import productos

# Lista del carrito
carrito = []


# Función para comprar productos
def comprar_producto():

    print("\nSeleccione un producto:")

    # Mostrar productos
    for i, producto in enumerate(productos):

        print(
            f"{i+1}. {producto['nombre']} - ${producto['precio']}"
        )

    try:

        opcion = int(input("Número del producto: ")) - 1
        cantidad = int(input("Cantidad: "))

        producto = productos[opcion]

        carrito.append({

            "nombre": producto["nombre"],
            "precio": producto["precio"],
            "cantidad": cantidad

        })

        print("Producto agregado al carrito")

    except:
        print("Error al agregar producto")


# Función para mostrar carrito
def ver_carrito():

    print("\n--- CARRITO DE COMPRAS ---")

    total = 0

    if len(carrito) == 0:
        print("El carrito está vacío")

    else:

        for item in carrito:

            subtotal = item["precio"] * item["cantidad"]

            total += subtotal

            print(
                f"{item['nombre']} x{item['cantidad']} = ${subtotal}"
            )

        print(f"TOTAL A PAGAR: ${total}")