import os
import sys

def get_base_path():
    """
    Obtiene la ruta base de ejecución.
    Maneja el caso de ejecución como script normal (.py) y como ejecutable congelado con PyInstaller.
    
    Returns:
        str: Ruta absoluta al directorio base.
    """
    if hasattr(sys, '_MEIPASS'):
        # Si se ejecuta como ejecutable congelado (PyInstaller)
        return sys._MEIPASS
    else:
        # Si se ejecuta como script normal
        # Obtenemos la ruta del directorio raíz del proyecto (dos niveles arriba de utils)
        # ip_fetch/app/utils/paths.py -> ip_fetch/app/utils -> ip_fetch/app -> ip_fetch
        return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def get_asset_path(filename):
    """
    Obtiene la ruta absoluta de un recurso en la carpeta assets.
    
    Args:
        filename (str): Nombre del archivo o ruta relativa dentro de assets.
        
    Returns:
        str: Ruta absoluta al archivo.
    """
    base_path = get_base_path()
    return os.path.join(base_path, 'assets', filename)
