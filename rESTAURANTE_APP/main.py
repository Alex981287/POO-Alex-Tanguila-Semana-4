# Importar las clases del proyecto
from Modelos.producto import Producto
from Modelos.cliente import Cliente
from Servicios.restaurante import Restaurante


# Crear un objeto restaurante
mi_restaurante = Restaurante("Delicias Amazonicas", "Archidona")

# Crear objetos de productos
producto1 = Producto("Seco de pollo", "Plato principal", 3.50)
producto2 = Producto("Jugo natural", "Bebida", 1.50)
producto3 = Producto("Maito de pescado", "Plato principal", 5.00)

# Crear objetos de clientes
cliente1 = Cliente("Carlos Alvarado", "0987654321", "carlos@gmail.com")
cliente2 = Cliente("Maria Mamallacta", "0998765432", "maria@gmail.com")

# Agregar productos al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Agregar clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar informacion del restaurante
print("================================")
print(" SISTEMA DE GESTION DE RESTAURANTE")
print("================================")

print(mi_restaurante)

# Mostrar productos y clientes
mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()

print("\nPrograma ejecutado correctamente.")
