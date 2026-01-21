"""
Módulo 2: Funciones y Modularización
En el backend, las funciones son bloques de construcción esenciales.
Cada 'ruta' o 'endpoint' de tu API será básicamente una función.
"""

# 1. Definiendo una Función
# Usamos 'def' seguido del nombre de la función y parámetros opcionales.

def saludar_usuario(nombre, es_premium=False):
    if es_premium:
        return f"¡Bienvenido VIP {nombre}! Gracias por tu apoyo."
    else:
        return f"Hola {nombre}. ¡Qué bueno verte!"

# 2. Llamando a la Función
mensaje = saludar_usuario("Juan", es_premium=True)
print(mensaje)

# 3. Funciones para procesar datos (Simulando lógica de backend)
def calcular_impuesto(monto, tasa=0.21):
    return monto * tasa

precio_producto = 100
impuesto = calcular_impuesto(precio_producto)
total = precio_producto + impuesto

print(f"Producto: ${precio_producto:.2f}") # Agregamos .2f para practicar el formato
print(f"Impuesto (IVA): ${impuesto:.2f}")
print(f"Total: ${total:.2f}")

# --- DESAFÍO 2 ---
# Crea una función llamada 'procesar_pedido' que reciba una lista de precios.
# La función debe:
# 1. Sumar los precios.
# 2. Si el total es mayor a 50, aplicar un descuento del 10%.
# 3. Retornar el total final.

# Pista: def procesar_pedido(precios): ...

# Escribe tu código y pruébalo con una lista aquí abajo:
