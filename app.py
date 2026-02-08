"""
App Principal - Punto de entrada de la aplicación
================================
Estructura modular:
- config.py          → Configuración global
- core/tray.py       → Sistema de bandeja
- ui/flyout.py       → Ventana flotante
- ui/styles.py       → Temas y estilos
- ui/components.py   → Componentes reutilizables
- actions/           → Acciones del menú
"""

import config
from core import SystemTrayApp
from ui import MenuItem, Theme
from actions import MenuActions


def create_menu_items(actions: MenuActions) -> list:
    """
    Crea la lista de ítems del menú.
    Modifica esta función para agregar/quitar opciones del menú.
    """
    return [
        MenuItem(
            icon="📁",
            title="Abrir carpeta",
            description="Abre la carpeta principal",
            action=actions.open_folder
        ),
        MenuItem(
            icon="🔄",
            title="Sincronizar",
            description="Sincroniza los archivos",
            action=actions.sync
        ),
        MenuItem(
            icon="⚙️",
            title="Configuración",
            description="Ajustes de la aplicación",
            action=actions.open_settings
        ),
        MenuItem(
            icon="📊",
            title="Estado",
            description="Ver estado del sistema",
            action=actions.show_status
        ),
        MenuItem(
            icon="❓",
            title="Ayuda",
            description="Obtener ayuda",
            action=actions.show_help
        ),
    ]


def main():
    """Función principal - Inicia la aplicación"""
    
    # Crear instancia de acciones
    actions = MenuActions()
    
    # Crear ítems del menú
    menu_items = create_menu_items(actions)
    
    # Crear y ejecutar la aplicación
    app = SystemTrayApp(
        icon_path=config.get_icon_path(),
        hover_text=config.APP_NAME,
        menu_items=menu_items,
        theme=Theme  # Cambiar a LightTheme para tema claro
    )
    
    # Pasar referencia de la app a las acciones (opcional)
    actions.app = app
    
    # Iniciar
    app.run()


if __name__ == '__main__':
    main()