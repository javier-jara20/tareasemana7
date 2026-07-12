from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu():
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")


def main():

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        # Registrar producto
        if opcion == "1":

            try:
                nombre = input("Nombre: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                disponible = input("¿Disponible? (s/n): ").lower() == "s"

                producto = Producto(
                    nombre,
                    categoria,
                    precio,
                    disponible
                )

                restaurante.registrar_producto(producto)

                print("\nProducto registrado correctamente.")

            except ValueError as error:
                print(f"\nError: {error}")

        # Listar productos
        elif opcion == "2":
            restaurante.listar_productos()

        # Buscar producto
        elif opcion == "3":

            nombre = input("Nombre del producto: ")

            producto = restaurante.buscar_producto(nombre)

            if producto:
                print()
                print(producto.mostrar_informacion())
            else:
                print("\nProducto no encontrado.")

        # Registrar cliente
        elif opcion == "4":

            try:

                id_cliente = int(input("ID: "))
                nombre = input("Nombre: ")
                correo = input("Correo: ")

                cliente = Cliente(
                    id_cliente,
                    nombre,
                    correo
                )

                restaurante.registrar_cliente(cliente)

                print("\nCliente registrado correctamente.")

            except ValueError:
                print("Ingrese un ID válido.")

        # Listar clientes
        elif opcion == "5":
            restaurante.listar_clientes()

        # Buscar cliente
        elif opcion == "6":

            try:

                id_cliente = int(input("Ingrese el ID: "))

                cliente = restaurante.buscar_cliente(id_cliente)

                if cliente:
                    print(f"\nID: {cliente.id_cliente}")
                    print(f"Nombre: {cliente.nombre}")
                    print(f"Correo: {cliente.correo}")
                else:
                    print("\nCliente no encontrado.")

            except ValueError:
                print("ID inválido.")

        # Salir
        elif opcion == "7":

            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción incorrecta.")


if __name__ == "__main__":
    main()