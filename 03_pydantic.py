"""
Módulo 4: Pydantic y Modelos de Datos
En el backend, no podemos confiar en los datos que envía el usuario. 
Pydantic nos ayuda a definir 'esquemas' para validar esa información.
"""

from pydantic import BaseModel
from typing import Optional

# 1. Definimos un Modelo
# Esto es como un 'contrato'. Si el usuario no envía el nombre como string,
# FastAPI devolverá un error automáticamente.

class Producto(BaseModel):
    id: Optional[int] = None
    nombre: str
    precio: float
    en_oferta: bool = False

# 2. Ejemplo de uso (fuera de FastAPI por ahora)
datos_validos = {
    "nombre": "Computadora",
    "precio": 1200.50
}

# Creamos una instancia del modelo
mi_producto = Producto(**datos_validos)

print(f"Producto creado: {mi_producto.nombre}")
print(f"Precio con IVA: {mi_producto.precio * 1.21:.2f}")

# ¿Qué pasa si enviamos datos inválidos?
# datos_invalidos = {"nombre": "Tablet", "precio": "Gratis"} # Esto daría error!

# --- DESAFÍO 3 ---
# Crea un modelo llamado 'Usuario' que tenga:
# - nombre (str)
# - email (str)
# - edad (int)
# - es_activo (bool, por defecto True)

# Luego instancia un usuario con tus datos y muéstralo en consola.

class Usuario(BaseModel):
    nombre: str
    email: str
    edad: int
    es_activo:bool = True

mis_datos = { "nombre": "Juan", "email": "vegajuanbautista@gmial.com", "edad" : 23}

nuevo_usuario = Usuario(**mis_datos)

print(nuevo_usuario)