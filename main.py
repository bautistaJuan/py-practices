"""
Módulo 3: Mi Primera API con FastAPI
Aquí es donde Python se convierte en un servidor web real.
"""

from fastapi import FastAPI

# Creamos la 'instancia' de la aplicación
app = FastAPI()

# Definimos una 'ruta' (endpoint)
@app.get("/")
def leer_raiz():
    return {"mensaje": "¡Hola Mundo! Mi primera API con Python funcionando."}

# Otra ruta con parámetros
@app.get("/saludar/{nombre}")
def saludar(nombre: str):
    return {"mensaje": f"Hola {nombre}, bienvenido al backend."}

# --- PRÓXIMO PASO ---
# Para correr esto, usa el comando:
# uvicorn main:app --reload
