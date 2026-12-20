# Clase que representa un producto del restaurante

class Producto:

    def __init__(self, nombre, categoria, precio):
        # Atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Metodo para mostrar la informacion del producto
    def __str__(self):
        return f"Producto: {self.nombre} | Categoria: {self.categoria} | Precio: ${self.precio:.2f}"
