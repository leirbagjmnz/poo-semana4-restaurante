# Punto de arranque del sistema de restaurante

# Importaciones desde los módulos del proyecto
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Creación del servicio principal
    restaurante = Restaurante("La Lojanita")

    # Creación de productos
    encebollado = Producto("Encebollado", "Plato fuerte", 3.50)
    seco = Producto("Seco de pollo", "Plato fuerte", 3.00)
    jugo = Producto("Jugo de naranjilla", "Bebida", 1.25)
    dulce_de_leche = Producto("Dulce de leche", "Postre", 1.50)

    # Registro de productos en el restaurante
    for producto in (encebollado, seco, jugo, dulce_de_leche):
        restaurante.agregar_producto(producto)

    # Creación y registro de clientes (datos ficticios)
    ana = Cliente("Ana Torres", "0000000001")
    luis = Cliente("Luis Mora", "0000000002")
    restaurante.agregar_cliente(ana)
    restaurante.agregar_cliente(luis)

    # Un producto agotado no se puede pedir
    dulce_de_leche.cambiar_disponibilidad(False)

    # Pedidos de los clientes
    ana.agregar_al_pedido(encebollado)
    ana.agregar_al_pedido(jugo)
    luis.agregar_al_pedido(seco)
    if not luis.agregar_al_pedido(dulce_de_leche):
        print(f"Lo sentimos, {dulce_de_leche.nombre} está agotado.")

    # Presentación de la información registrada
    print(f"\n{restaurante}")
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()
    restaurante.mostrar_pedidos()


if __name__ == "__main__":
    main()
