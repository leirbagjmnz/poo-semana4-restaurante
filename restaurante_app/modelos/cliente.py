# Modelo que representa un cliente del restaurante


class Cliente:
    """Persona que realiza pedidos en el restaurante."""

    def __init__(self, nombre, cedula):
        # Atributos del cliente
        self.nombre = nombre
        self.cedula = cedula
        self.pedido = []  # Lista de productos que ha pedido

    def agregar_al_pedido(self, producto):
        """Agrega un producto al pedido solo si está disponible."""
        if producto.disponible:
            self.pedido.append(producto)
            return True
        return False

    def calcular_total(self):
        """Suma el precio de los productos pedidos."""
        total = 0
        for producto in self.pedido:
            total += producto.precio
        return total

    def __str__(self):
        return f"{self.nombre} - C.I. {self.cedula}"
