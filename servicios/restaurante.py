class Restaurante:
    """
    Clase encargada de administrar productos y clientes.
    """

    def __init__(self):
        self.productos = []
        self.clientes = []

    # ===========================
    # PRODUCTOS
    # ===========================

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def listar_productos(self):

        if not self.productos:
            print("\nNo existen productos registrados.")
            return

        print("\n====== PRODUCTOS ======")

        for producto in self.productos:
            print(producto.mostrar_informacion())
            print("-" * 30)

    def buscar_producto(self, nombre):

        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    # ===========================
    # CLIENTES
    # ===========================

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def listar_clientes(self):

        if not self.clientes:
            print("\nNo existen clientes registrados.")
            return

        print("\n====== CLIENTES ======")

        for cliente in self.clientes:
            print(f"ID: {cliente.id_cliente}")
            print(f"Nombre: {cliente.nombre}")
            print(f"Correo: {cliente.correo}")
            print("-" * 30)

    def buscar_cliente(self, id_cliente):

        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente

        return None