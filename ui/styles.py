"""
Estilos y temas de la interfaz de usuario
"""


class Theme:
    """Tema de colores para la aplicación"""
    
    # Colores principales
    BG_PRIMARY = "#2d2d2d"
    BG_SECONDARY = "#3d3d3d"
    BG_HOVER = "#4d4d4d"
    
    # Texto
    FG_PRIMARY = "#ffffff"
    FG_SECONDARY = "#888888"
    FG_MUTED = "#666666"
    
    # Acentos
    ACCENT = "#0078d4"
    ACCENT_HOVER = "#1084d8"
    
    # Estados
    SUCCESS = "#5cb85c"
    WARNING = "#f0ad4e"
    DANGER = "#d9534f"
    DANGER_HOVER = "#c9302c"
    
    # Bordes
    BORDER = "#555555"
    
    # Fuentes
    FONT_FAMILY = "Segoe UI"
    FONT_FAMILY_EMOJI = "Segoe UI Emoji"
    
    # Tamaños de fuente
    FONT_SIZE_TITLE = 16
    FONT_SIZE_NORMAL = 11
    FONT_SIZE_SMALL = 9
    FONT_SIZE_ICON = 16


class DarkTheme(Theme):
    """Tema oscuro (por defecto)"""
    pass


class LightTheme(Theme):
    """Tema claro"""
    BG_PRIMARY = "#f5f5f5"
    BG_SECONDARY = "#e0e0e0"
    BG_HOVER = "#d0d0d0"
    
    FG_PRIMARY = "#1a1a1a"
    FG_SECONDARY = "#666666"
    FG_MUTED = "#888888"
    
    BORDER = "#cccccc"
