"""
Acciones del menú - Personaliza aquí las funciones de cada opción
"""

import os
import webbrowser
from typing import Callable


class MenuActions:
    """
    Clase que contiene todas las acciones del menú.
    Personaliza estos métodos según las necesidades de tu aplicación.
    """
    
    def __init__(self, app_reference=None):
        """
        Args:
            app_reference: Referencia a la aplicación principal para acceder
                          a su estado o métodos si es necesario.
        """
        self.app = app_reference
    
    def open_folder(self):
        """Abre la carpeta principal"""
        print("📁 Abriendo carpeta...")
        folder_path = os.path.expanduser("~")
        os.startfile(folder_path)
    
    def sync(self):
        """Sincroniza los archivos"""
        print("🔄 Sincronizando...")
        # TODO: Implementar lógica de sincronización
        # Ejemplo:
        # self.app.sync_service.start_sync()
    
    def open_settings(self):
        """Abre la configuración"""
        print("⚙️ Abriendo configuración...")
        # TODO: Implementar ventana de configuración
        # Ejemplo:
        # settings_window = SettingsWindow(self.app)
        # settings_window.show()
    
    def show_status(self):
        """Muestra el estado del sistema"""
        print("📊 Mostrando estado...")
        # TODO: Implementar vista de estado
        # Ejemplo:
        # status = self.app.get_status()
        # StatusDialog(status).show()
    
    def show_help(self):
        """Muestra la ayuda"""
        print("❓ Mostrando ayuda...")
        # Abrir documentación en el navegador
        # webbrowser.open("https://tu-app.com/docs")
    
    def custom_action(self, action_name: str):
        """
        Método genérico para acciones personalizadas.
        Útil para extender la funcionalidad dinámicamente.
        """
        print(f"Ejecutando acción personalizada: {action_name}")


# Instancia global de acciones (opcional, para uso directo)
actions = MenuActions()
