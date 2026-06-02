#!/usr/bin/env python3
"""Script simple para una ferretería con clientes y facturación."""

from datetime import datetime

clientes = []
productos = [
    {"id": 1, "nombre": "Martillo", "precio": 15.50, "stock": 20},
    {"id": 2, "nombre": "Taladro", "precio": 120.00, "stock": 8},
    {"id": 3, "nombre": "Tornillo (x100)", "precio": 5.00, "stock": 50},
    {"id": 4, "nombre": "Cinta métrica", "precio": 8.75, "stock": 25},
    {"id": 5, "nombre": "Llave inglesa", "precio": 18.90, "stock": 15},
]

facturas = []


def mostrar_menu():
    print("\n--- Ferretería " "Mi Ferretería" " ---")
    print("1. Registrar cliente")
    print("2. Listar clientes")
    print("3. Mostrar productos")
    print("4. Crear factura")
    print("5. Listar facturas")
    print("6. Salir")


def registrar_cliente():
    print("\n== Registrar cliente ==")
    nombre = input("Nombre: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return
    telefono = input("Teléfono: ").strip()
    correo = input("Correo electrónico: ").strip()
    cliente = {
        "id": len(clientes) + 1,
        "nombre": nombre,
        "telefono": telefono,
        "correo": correo,
    }
    clientes.append(cliente)
    print(f"Cliente registrado con ID {cliente['id']}.")


def listar_clientes():
    print("\n== Clientes registrados ==")
    if not clientes:
        print("No hay clientes registrados.")
        return
    for cliente in clientes:
        print(f"{cliente['id']}. {cliente['nombre']} - Tel: {cliente['telefono']} - Correo: {cliente['correo']}")


def mostrar_productos():
    print("\n== Productos disponibles ==")
    for producto in productos:
        print(f"{producto['id']}. {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")


def buscar_cliente_por_id(cliente_id):
    for cliente in clientes:
        if cliente['id'] == cliente_id:
            return cliente
    return None


def buscar_producto_por_id(producto_id):
    for producto in productos:
        if producto['id'] == producto_id:
            return producto
    return None


def crear_factura():
    if not clientes:
        print("Debe registrar al menos un cliente antes de crear una factura.")
        return

    print("\n== Crear factura ==")
    listar_clientes()
    try:
        cliente_id = int(input("ID del cliente: "))
    except ValueError:
        print("ID inválido.")
        return

    cliente = buscar_cliente_por_id(cliente_id)
    if cliente is None:
        print("Cliente no encontrado.")
        return

    line_items = []
    while True:
        mostrar_productos()
        try:
            producto_id = int(input("ID del producto (0 para terminar): "))
        except ValueError:
            print("ID inválido.")
            continue

        if producto_id == 0:
            break

        producto = buscar_producto_por_id(producto_id)
        if producto is None:
            print("Producto no encontrado.")
            continue

        try:
            cantidad = int(input(f"Cantidad de {producto['nombre']}: "))
        except ValueError:
            print("Cantidad inválida.")
            continue

        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
            continue

        if cantidad > producto['stock']:
            print(f"No hay suficiente stock. Stock disponible: {producto['stock']}")
            continue

        subtotal = cantidad * producto['precio']
        line_items.append({
            "producto_id": producto['id'],
            "nombre": producto['nombre'],
            "cantidad": cantidad,
            "precio": producto['precio'],
            "subtotal": subtotal,
        })
        producto['stock'] -= cantidad
        print(f"Agregado {cantidad} x {producto['nombre']} al carrito.")

    if not line_items:
        print("No se agregó ningún producto a la factura.")
        return

    total = sum(item['subtotal'] for item in line_items)
    factura = {
        "id": len(facturas) + 1,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cliente": cliente,
        "items": line_items,
        "total": total,
    }
    facturas.append(factura)
    print_factura(factura)


def print_factura(factura):
    print("\n=== Factura creada ===")
    print(f"Factura: {factura['id']}")
    print(f"Fecha: {factura['fecha']}")
    print(f"Cliente: {factura['cliente']['nombre']}")
    print("Productos:")
    for item in factura['items']:
        print(f" - {item['cantidad']} x {item['nombre']} @ ${item['precio']:.2f} = ${item['subtotal']:.2f}")
    print(f"Total: ${factura['total']:.2f}")


def listar_facturas():
    print("\n== Facturas emitidas ==")
    if not facturas:
        print("No hay facturas registradas.")
        return
    for factura in facturas:
        print(f"Factura {factura['id']} | Cliente: {factura['cliente']['nombre']} | Fecha: {factura['fecha']} | Total: ${factura['total']:.2f}")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            listar_clientes()
        elif opcion == "3":
            mostrar_productos()
        elif opcion == "4":
            crear_factura()
        elif opcion == "5":
            listar_facturas()
        elif opcion == "6":
            print("Gracias por usar el sistema de facturación de la ferretería.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()
