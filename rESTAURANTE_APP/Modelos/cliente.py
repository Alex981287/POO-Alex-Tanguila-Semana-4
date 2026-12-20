# Clase que representa un cliente del restaurante

class Cliente:

    def __init__(self, nombre, telefono, correo):
        # Atributos del cliente
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    # Metodo para mostrar la informacion del cliente
    def __str__(self):
        return f"Cliente: {self.nombre} | Telefono: {self.telefono} | Correo: {self.correo}"
