import sys
import ctypes

# Asegurar que el directorio actual está en el path para las importaciones
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.gui.main_window import MainWindow

def main():
    """
    Punto de entrada principal de la aplicación.
    """
    # Configurar AppID para Windows
    try:
        myappid = 'mycompany.mypublicip.fetcher.1.0' 
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass

    app = MainWindow()
    
    try:
        app.mainloop()
    except KeyboardInterrupt:
        sys.exit()

if __name__ == "__main__":
    main()
