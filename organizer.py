import os
import shutil

downloads_folder = r"C:\Users\Alonso\Downloads"

# Categorías
folders = {
    "Imagenes": [".jpg", ".png", ".jpeg"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Programas": [".exe", ".msi"],
    "Comprimidos": [".zip", ".rar"],
}

# Funcion para mover archivos
def move_file(file_path, folder_path, filename):

    try:
        shutil.move(file_path, os.path.join(folder_path, filename))
        print(f"{filename} movido a {folder_path}")

    except Exception as e:
        print(f"Error moviendo {filename}: {e}")


for filename in os.listdir(downloads_folder):

    file_path = os.path.join(downloads_folder, filename)

    # Verifica si es un archivo
    if os.path.isfile(file_path):

        extension = os.path.splitext(filename)[1].lower()

        for folder_name, extensions in folders.items():

            if extension in extensions:

                folder_path = os.path.join(downloads_folder, folder_name)

                # Crear carpeta si no existe
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)

                # Mover archivo
                move_file(file_path, folder_path, filename)