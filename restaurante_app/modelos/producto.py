# Modelo que representa un producto del restaurante


class Producto:
    """Plato, bebida o postre que ofrece el restaurante."""

    def __init__(self, nombre, categoria, precio):
        # Atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = True

    def cambiar_disponibilidad(self, disponible):
        """Marca el producto como disponible o agotado."""
        self.disponible = disponible

    def __str__(self):
        # Texto que se muestra al imprimir el objeto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} - {estado}"
