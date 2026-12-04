def facturacion():
    try:
        monto = float(input("Monto bruto de la compra: "))
        if monto < 0:
            print("El monto no puede ser negativo.")
            return

        tipo = input("Tipo de cliente (Regular/VIP/Corporativo): ").strip().capitalize()
        if tipo not in ("Regular", "Vip", "Corporativo"):
            print("Tipo de cliente inválido.")
            return

        articulos = int(input("Cantidad de artículos: "))
        if articulos < 0:
            print("La cantidad de artículos no puede ser negativa.")
            return

        descuento = 0.0

        if tipo == "Vip":
            if monto > 500000:
                descuento = 0.15
        elif tipo == "Corporativo":
            descuento = 0.10
            if articulos > 20:
                descuento += 0.05
        elif tipo == "Regular":
            if monto > 300000:
                descuento = 0.05

        valor_descuento = monto * descuento
        subtotal = monto - valor_descuento
        iva = subtotal * 0.19
        total = subtotal + iva

        print("\n DESGLOSE DE FACTURA ")
        print(f"Monto bruto:      ${monto:,.2f}")
        print(f"Descuento ({descuento*100:.0f}%): ${valor_descuento:,.2f}")
        print(f"Subtotal:         ${subtotal:,.2f}")
        print(f"IVA (19%):        ${iva:,.2f}")
        print(f"TOTAL FINAL:      ${total:,.2f}")

    except ValueError:
        print("Entrada inválida. Ingrese valores numéricos.")

facturacion()