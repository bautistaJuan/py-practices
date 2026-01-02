import os
import shutil

def organizar_archivos():
    # 1. obtener lista de archivos de la carpeta actual
    files = os.listdir('.')
    # 2. recorrer cada archivo
    for file in files:
        # 3. verificar que sea un archivo (no carpeta)
        if os.path.isfile(file):
            # 4. obtener la extension
            extension = os.path.splitext(file)[1][1:]  # sin el punto
            if extension:  # solo si hay extension
                # 5. decidir carpeta destino segun extension
                dest_folder = extension.upper()
                # 6. crear carpeta si no existe
                if not os.path.exists(dest_folder):
                    os.makedirs(dest_folder)
                # 7. mover archivo
                shutil.move(file, os.path.join(dest_folder, file))
    pass

if __name__ == "__main__":
    organizar_archivos()