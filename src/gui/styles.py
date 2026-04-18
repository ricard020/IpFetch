from tkinter import ttk
import tkinter as tk

# Colores modernos
BG_COLOR = "#f0f2f5"
ACCENT_COLOR = "#007bff"
TEXT_COLOR = "#333333"
SUCCESS_COLOR = "#28a745"
ERROR_COLOR = "#dc3545"

# Estilos adicionales
BTN_BG = "#e1e4e8"
BTN_ACTIVE = "#d1d5da"
BTN_PRESSED = "#c8cdd2"

def configure_styles(root):
    """
    Configura los estilos globales para los widgets ttk.
    """
    style = ttk.Style()
    
    # Intentar usar tema 'clam' si está disponible
    try:
        style.theme_use('clam') 
    except:
        pass
    
    # Configuración base para Frame
    style.configure("TFrame", background=BG_COLOR)
    
    # Configurar etiquetas base
    style.configure("TLabel", 
                   background=BG_COLOR, 
                   foreground=TEXT_COLOR, 
                   font=("Segoe UI", 12)) # Fuente agrandada
    
    # Etiqueta de Título
    style.configure("Header.TLabel", 
                   background=BG_COLOR, 
                   foreground="#1a1a1a", 
                   font=("Segoe UI", 16, "bold")) # Fuente agrandada
    
    # Etiqueta de Estado
    style.configure("Status.TLabel", 
                   background=BG_COLOR, 
                   foreground="#666666", 
                   font=("Segoe UI", 10)) # Fuente agrandada
    
    # Estilo de botón personalizado
    style.configure("TButton", 
                    font=("Segoe UI", 11), # Fuente de botón agrandada
                    padding=8, # Padding agrandado
                    borderwidth=1,
                    background=BTN_BG,
                    foreground=TEXT_COLOR,
                    focuscolor=BTN_BG) # Color de foco igual al fondo
    
    style.map("TButton",
        background=[('active', BTN_ACTIVE), ('pressed', BTN_PRESSED)],
        foreground=[('disabled', '#a0a0a0')],
        focuscolor=[('active', BTN_ACTIVE), ('pressed', BTN_PRESSED)] 
    )

    # Configuración de fondo de la ventana principal
    root.configure(bg=BG_COLOR)
