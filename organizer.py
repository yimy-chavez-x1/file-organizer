from pathlib import Path
import shutil 

EXTENSIONES = {
    ".mp4": "Videos",
    ".mp3": "Music",
    ".jpg": "Imagenes",
    ".png": "Imagenes",
    ".jpeg": "Imagenes",
    ".pdf": "Documentos",
    ".docx": "Documentos",
    ".doc": "Documentos",
    ".xlsx": "Documentos",
    ".pptx": "Documentos",
    ".exe": "Instaladores",
    ".msi": "Instaladores",
    ".zip": "Comprimidos",
    ".rar": "Comprimidos",
    ".7z": "Comprimidos",
    ".txt": "Documentos",
    ".gif": "Imagenes",
    ".webp": "Imagenes",

}

def organizar_descargas():
    descargas = Path.home() / "Downloads"
    for archivo in descargas.iterdir():
        if archivo.is_file():
            extension = archivo.suffix.lower()
            if extension in EXTENSIONES:
                destino = descargas / EXTENSIONES[extension]
                destino.mkdir(exist_ok=True)
                final = destino / archivo.name
                numero = 1
                while final.exists():  # no sobrescribir archivos con el mismo nombre
                    final = destino / f"{archivo.stem} ({numero}){archivo.suffix}"
                    numero += 1
                shutil.move(str(archivo), str(final))

if __name__ == "__main__":
    organizar_descargas()
