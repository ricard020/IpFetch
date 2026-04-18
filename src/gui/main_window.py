import tkinter as tk
from tkinter import ttk, messagebox
import threading
import os

from src.logic.ip_service import get_public_ip
from src.gui.styles import configure_styles

from src.utils.paths import get_asset_path

class MainWindow(tk.Tk):
    """
    Ventana principal de la aplicación IP Fetch.
    Maneja la lógica de la UI y las interacciones del usuario.
    """
    def __init__(self, title="IPFetch | Acceso directo a tu identidad pública"):
        super().__init__()
        
        self.title(title)
        self.configure_window()
        self.configure_styles()
        self.create_widgets()
        
        # Iniciar la carga de la IP
        self.update_ip()
        
    def configure_window(self):
        """Configuración general de la ventana."""
        # Dimensiones
        window_width = 450
        window_height = 280
        
        # Centrar
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        center_x = int((screen_width / 2) - (window_width / 2))
        center_y = int((screen_height / 2) - (window_height / 2))
        
        self.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
        self.resizable(False, False)
        
        # Icono
        try:
            icon_path = get_asset_path(os.path.join("logo", "logo-ico.ico"))
            self.iconbitmap(icon_path)
        except Exception:
            pass # Si falla, simplemente no muestra el icono personalizado

    def configure_styles(self):
        """Aplica los estilos definidos en el módulo de estilos."""
        configure_styles(self)

    def create_widgets(self):
        """Crea los widgets de la interfaz."""
        # Marco principal
        main_frame = ttk.Frame(self, padding="30")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        lbl_title = ttk.Label(main_frame, text="Tu IP Pública:", style="Header.TLabel")
        lbl_title.pack(pady=(10, 5))
        
        # Etiqueta IP (Guardamos referencia para actualizar)
        self.lbl_ip = ttk.Label(main_frame, text="...", font=("Consolas", 26, "bold"), foreground="#555555")
        self.lbl_ip.pack(pady=(5, 15))
        
        # Marco botones
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        # Botón Copiar
        self.btn_copy = ttk.Button(btn_frame, text="Copiar", command=self.copy_ip, state="disabled")
        self.btn_copy.pack(side=tk.LEFT, expand=True, padx=8, fill=tk.X)
        
        # Botón Actualizar
        self.btn_refresh = ttk.Button(btn_frame, text="Actualizar", command=self.update_ip)
        self.btn_refresh.pack(side=tk.LEFT, expand=True, padx=8, fill=tk.X)
        
        # Etiqueta Estado
        self.lbl_status = ttk.Label(main_frame, text="", style="Status.TLabel", justify=tk.CENTER)
        self.lbl_status.pack(pady=(5, 0))

    def update_ip(self):
        """Inicia el proceso de actualización de IP en un hilo secundario."""
        self.btn_refresh.config(state="disabled")
        self.lbl_ip.config(text="Cargando...", foreground="gray")
        self.lbl_status.config(text="", foreground="black")
        
        # Ejecutar en hilo separado para no bloquear la UI
        threading.Thread(target=self._fetch_ip_task, daemon=True).start()

    def _fetch_ip_task(self):
        """Tarea de fondo para obtener la IP."""
        ip = get_public_ip()
        # Actualizar UI en el hilo principal
        self.after(0, lambda: self._finish_update(ip))

    def _finish_update(self, ip):
        """Callback llamado una vez se obtiene la respuesta."""
        if ip:
            self.lbl_ip.config(text=ip, foreground="#28a745") # Verde éxito
            self.btn_copy.config(state="normal")
            self.lbl_status.config(text="IP actualizada", foreground="green")
        else:
            self.lbl_ip.config(text="Error", foreground="red")
            self.lbl_status.config(text="Error al conectar", foreground="red")
        
        self.btn_refresh.config(state="normal")

    def copy_ip(self):
        """Copia la IP actual al portapapeles."""
        ip = self.lbl_ip.cget("text")
        if ip and "Error" not in ip and "Cargando" not in ip:
            self.clipboard_clear()
            self.clipboard_append(ip)
            self.update() # Refrescar portapapeles
            self.lbl_status.config(text="IP copiada", foreground="blue")
