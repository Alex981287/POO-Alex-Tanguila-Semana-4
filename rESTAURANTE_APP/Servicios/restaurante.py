# Importar las clases de los modelos
from Modelos.producto import Producto
from Modelos.cliente import Cliente


# Clase que administra el restaurante
class Restaurante:

    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []
        self.clientes = []

    # Metodo para agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Metodo para agregar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Metodo para mostrar los productos
    def mostrar_productos(self):
        print("\nPRODUCTOS DEL RESTAURANTE")
        for producto in self.productos:
            print(producto)

    # Metodo para mostrar los clientes
    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS")
        for cliente in self.clientes:
            print(cliente)

    # Metodo para mostrar informacion del restaurante
    def __str__(self):
        return f"Restaurante: {self.nombre} | Direccion: {self.direccion}"
