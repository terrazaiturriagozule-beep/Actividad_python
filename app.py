# ==========================================
# APP PRINCIPAL - TIENDA DE ROPA
# ==========================================

from productos import ver_productos
from compras import comprar_producto, ver_carrito, carrito
from historial import guardar_compra, ver_historial


while True:

    print("\n===== TIENDA DE ROPA =====")
    print("1. Ver productos")
    print("2. Comprar ropa")
    print("3. Ver carrito")
    print("4. Finalizar compra")
    print("5. Ver historial")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    # Mostrar productos
    if opcion == "1":
        ver_productos()

    # Comprar productos
    elif opcion == "2":
        comprar_producto()

    # Ver carrito
    elif opcion == "3":
        ver_carrito()

    # Finalizar compra
    elif opcion == "4":

        if len(carrito) == 0:
            print("El carrito está vacío")

        else:
            guardar_compra(carrito)
            print("Compra realizada correctamente")
            carrito.clear()

    # Mostrar historial
    elif opcion == "5":
        ver_historial()

    # Salir
    elif opcion == "6":
        print("Gracias por visitar la tienda")
        break

    else:
        print("Opción inválida")