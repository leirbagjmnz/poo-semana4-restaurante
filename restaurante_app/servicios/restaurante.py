# Servicio que administra los productos y clientes del restaurante


class Restaurante:
    """Gestiona las operaciones principales del sistema."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un producto en el restaurante."""
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        """Registra un cliente en el restaurante."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\n--- Productos ---")
        for producto in self.productos:
            print(producto)  # Usa el método __str__ de Producto

    def mostrar_clientes(self):
        print("\n--- Clientes ---")
        for cliente in self.clientes:
            print(cliente)  # Usa el método __str__ de Cliente

    def mostrar_pedidos(self):
        print("\n--- Pedidos ---")
        for cliente in self.clientes:
            print(f"Pedido de {cliente.nombre}:")
            for producto in cliente.pedido:
                print(f"  * {producto.nombre}: ${producto.precio:.2f}")
            print(f"  Total: ${cliente.calcular_total():.2f}")

    def __str__(self):
        return (f"Restaurante {self.nombre}: {len(self.productos)} productos, "
                f"{len(self.clientes)} clientes")
