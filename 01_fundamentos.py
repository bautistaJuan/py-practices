"""
Módulo 1: Fundamentos de Python para Backend
En este archivo aprenderemos lo básico: variables, tipos de datos y control de flujo.
"""

# 1. Variables y Tipos de Datos
# El backend se trata de procesar datos. Aquí los tipos más comunes:

nombre = "Juan"          # String (Texto)
edad = 25                # Integer (Número entero)
precio = 19.99           # Float (Número decimal)
es_admin = True          # Boolean (Verdadero/Falsos)

# 2. Listas y Diccionarios (Estructuras de datos)
# Imagina que tienes una lista de productos o un usuario de una base de datos.

frutas = ["manzana", "banana", "naranja"]
usuario = {
    "nombre": "Juan",
    "email": "juan@example.com",
    "puntos": 100
}

# 3. Control de Flujo (Lógica)
print(f"Hola {nombre}, bienvenido al curso de Backend.")

if edad >= 18:
    print("Eres mayor de edad, puedes crear una cuenta.")
else:
    print("Debes ser mayor de edad.")

# 4. Bucles (Procesar múltiples elementos)
print("\nLista de frutas disponibles:")
for fruta in frutas:
    print(f"- {fruta}")

# --- DESAFÍO PARA TI ---
# Crea una lista llamada 'pedidos' que contenga 3 números (precios).
# Luego, usa un bucle 'for' para sumar esos precios y mostrar el total.
# Escribe tu código debajo de este comentario:

pedidos = [10.99, 5.49, 3.99]

total = 0
for pedido in pedidos:
    total += pedido

print(f"El total de los pedidos es: {total}")
