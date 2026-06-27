# Archivo principal del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante()

# Crear productos
producto1 = Producto("Hamburguesa", 6.50, 15, True)
producto2 = Producto("Jugo Natural", 2.75, 20, True)

# Crear clientes
cliente1 = Cliente("María López", 23, "0991234567", True)
cliente2 = Cliente("Carlos Pérez", 30, "0987654321", False)

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la información registrada
restaurante.mostrar_productos()
restaurante.mostrar_clientes()

