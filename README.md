# IpFetch | Consultor de IP Publica

<img src="assets/logo/logo-png.png" width="200" alt="IpFetch Logo">

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)

IpFetch es una utilidad minimalista de escritorio que permite conocer tu direccion IP publica de forma instantanea, diseñada para desarrolladores y administradores que requieren esta informacion frecuentemente.

## Vista Previa

![Captura de pantalla](assets/images/screenshot.png)

## Caracteristicas Principales

- **Consulta Rapida:** Obtiene la IP con un solo clic.
- **Portabilidad:** Aplicacion liviana con consumo minimo de recursos.
- **Copiado Rapido:** Permite copiar la direccion al portapapeles con un boton.
- **Diseño Moderno:** Interfaz oscura adaptada a entornos de desarrollo.

## Requisitos

- Python 3.8 o superior.
- Conexion a internet activa.

## Instalacion

1. Clona el repositorio o descarga los archivos.
2. Abre una terminal en la carpeta del proyecto.
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta el programa:
   ```bash
   python main.py
   ```
2. Haz clic en el boton de consulta.
3. Copia la IP mostrada segun lo necesites.

## Estructura del Proyecto

```text
Ip publica/
├── main.py                    # Punto de entrada principal
├── requirements.txt           # Dependencias (requests)
├── assets/                    # Iconos
├── src/                       # Codigo fuente
│   ├── core/                  # Logica de consulta
│   ├── ui/                    # Ventana principal y estilos
│   └── utils/                 # Utilidades de ruta
```

## Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - GUI
- [Requests](https://docs.python-requests.org/) - API consuming

## Licencia

Este proyecto es de uso libre para propositos educativos y personales.

## Autor

- **Ricardo** - [GitHub](https://github.com/[tu-usuario])
