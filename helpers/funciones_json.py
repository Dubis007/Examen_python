import json
import os

# Determinamos dinámicamente la ruta a la carpeta 'data' desde 'helpers/'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data"))


def obtener_ruta_archivo(nombre_archivo):
    """Garantiza la existencia de la carpeta 'data' y retorna la ruta del archivo .json."""
    os.makedirs(DATA_DIR, exist_ok=True)
    return os.path.join(DATA_DIR, f"{nombre_archivo}.json")


def guardar_en_json(nombre_archivo, nuevo_registro):
    """Carga los registros existentes de un archivo JSON, agrega el nuevo registro y vuelve a guardar."""
    try:
        ruta = obtener_ruta_archivo(nombre_archivo)
        registros = leer_archivo_json(nombre_archivo)
        
        registros.append(nuevo_registro)
        
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(registros, archivo, ensure_ascii=False, indent=4)
        print(f"¡Registro guardado exitosamente en '{nombre_archivo}.json'!\n")
        return True
    except Exception as e:
        print(f"Error al escribir en '{nombre_archivo}.json': {e}")
        return False


def leer_archivo_json(nombre_archivo):
    """Lee el contenido de un archivo JSON y retorna la lista de registros."""
    ruta = obtener_ruta_archivo(nombre_archivo)
    
    if not os.path.exists(ruta):
        return []

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            # Si el archivo está vacío, retornamos una lista vacía
            if os.path.getsize(ruta) == 0:
                return []
            registros = json.load(archivo)
            if isinstance(registros, list):
                return registros
            return []
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    except Exception as e:
        print(f"Error al leer el archivo '{nombre_archivo}.json': {e}")
        return []


def calcular_tamaño(name):
    """Calcula la cantidad de caracteres de una cadena ignorando los espacios."""
    try:
        sin_espacios = name.replace(" ", "")
        return len(sin_espacios)
    except Exception:
        return 0