# ==========================================
# MÓDULO HISTORIAL
# ==========================================

# Lista donde se guardan las compras
historial = []


# Guardar compra
def guardar_compra(carrito):

    historial.append(carrito.copy())


# Mostrar historial
def ver_historial():

    print("\n--- HISTORIAL DE COMPRAS ---")

    if len(historial) == 0:

        print("No hay compras registradas")

    else:

        for compra in historial:

            total = 0

            for item in compra:

                subtotal = item["precio"] * item["cantidad"]

                total += subtotal

                print(
                    f"{item['nombre']} x{item['cantidad']} = ${subtotal}"
                )

            print(f"TOTAL COMPRA: ${total}")
            print("--------------------------")