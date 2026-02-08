"""
Configuración global de la aplicación
"""

import os

# ===== INFORMACIÓN DE LA APLICACIÓN =====
APP_NAME = "Mi Aplicación"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Aplicación de bandeja del sistema"

# ===== RUTAS =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ICON_PATH = os.path.join(BASE_DIR, "icon.ico")

# ===== VENTANA FLYOUT =====
FLYOUT_WIDTH = 350
FLYOUT_HEIGHT = 400

# ===== MENSAJES DE WINDOWS =====
WM_TRAYICON = 20  # Offset para WM_USER


def get_icon_path():
    """Retorna la ruta del icono si existe, None si no"""
    if os.path.exists(ICON_PATH):
        return ICON_PATH
    return None
