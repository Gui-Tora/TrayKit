"""
Sistema de bandeja del sistema (System Tray)
"""

import os
import threading
from typing import List, Optional

import win32api
import win32con
import win32gui

try:
    import winxpgui as win32gui
except ImportError:
    pass

import config
from ui.flyout import FlyoutWindow
from ui.components import MenuItem
from ui.styles import Theme


class SystemTrayApp:
    """Aplicación de bandeja del sistema"""
    
    def __init__(
        self,
        icon_path: Optional[str] = None,
        hover_text: str = config.APP_NAME,
        menu_items: List[MenuItem] = None,
        theme: Theme = Theme
    ):
        self.icon_path = icon_path or config.get_icon_path()
        self.hover_text = hover_text
        self.menu_items = menu_items or []
        self.theme = theme
        
        self.hwnd = None
        self.notify_id = None
        self.flyout: Optional[FlyoutWindow] = None
        self.flyout_thread: Optional[threading.Thread] = None
        
        # Crear flyout
        self._setup_flyout()
        
        # Crear ventana oculta para manejar mensajes
        self._create_window()
    
    def _setup_flyout(self):
        """Configura la ventana flyout"""
        self.flyout = FlyoutWindow(
            title=config.APP_NAME,
            subtitle="Sistema activo",
            menu_items=self.menu_items,
            theme=self.theme,
            on_quit=self.quit
        )
    
    def _create_window(self):
        """Crea la ventana oculta para recibir mensajes del sistema"""
        message_map = {
            win32gui.RegisterWindowMessage("TaskbarCreated"): self._on_restart,
            win32con.WM_DESTROY: self._on_destroy,
            win32con.WM_COMMAND: self._on_command,
            win32con.WM_USER + config.WM_TRAYICON: self._on_notify,
        }
        
        # Registrar clase de ventana
        wc = win32gui.WNDCLASS()
        hinst = wc.hInstance = win32gui.GetModuleHandle(None)
        wc.lpszClassName = f"{config.APP_NAME}TrayWindow"
        wc.style = win32con.CS_VREDRAW | win32con.CS_HREDRAW
        wc.hCursor = win32gui.LoadCursor(0, win32con.IDC_ARROW)
        wc.hbrBackground = win32con.COLOR_WINDOW
        wc.lpfnWndProc = message_map
        
        classAtom = win32gui.RegisterClass(wc)
        
        # Crear ventana
        style = win32con.WS_OVERLAPPED | win32con.WS_SYSMENU
        self.hwnd = win32gui.CreateWindow(
            classAtom, f"{config.APP_NAME}Window", style,
            0, 0, win32con.CW_USEDEFAULT, win32con.CW_USEDEFAULT,
            0, 0, hinst, None
        )
        win32gui.UpdateWindow(self.hwnd)
        
        # Añadir icono a la bandeja
        self._refresh_icon()
    
    def _refresh_icon(self):
        """Añade o actualiza el icono en la bandeja del sistema"""
        hinst = win32gui.GetModuleHandle(None)
        
        # Cargar icono
        if self.icon_path and os.path.isfile(self.icon_path):
            icon_flags = win32con.LR_LOADFROMFILE | win32con.LR_DEFAULTSIZE
            hicon = win32gui.LoadImage(
                hinst, self.icon_path, win32con.IMAGE_ICON, 0, 0, icon_flags
            )
        else:
            hicon = win32gui.LoadIcon(0, win32con.IDI_APPLICATION)
        
        # Configurar notify icon
        flags = win32gui.NIF_ICON | win32gui.NIF_MESSAGE | win32gui.NIF_TIP
        nid = (
            self.hwnd, 0, flags,
            win32con.WM_USER + config.WM_TRAYICON,
            hicon, self.hover_text
        )
        
        if self.notify_id:
            win32gui.Shell_NotifyIcon(win32gui.NIM_MODIFY, nid)
        else:
            win32gui.Shell_NotifyIcon(win32gui.NIM_ADD, nid)
        
        self.notify_id = nid
    
    def _on_restart(self, hwnd, msg, wparam, lparam):
        """Reinicia el icono si el explorador se reinicia"""
        self._refresh_icon()
        return 0
    
    def _on_destroy(self, hwnd, msg, wparam, lparam):
        """Limpia al destruir la ventana"""
        nid = (self.hwnd, 0)
        win32gui.Shell_NotifyIcon(win32gui.NIM_DELETE, nid)
        win32gui.PostQuitMessage(0)
        return 0
    
    def _on_notify(self, hwnd, msg, wparam, lparam):
        """Maneja clicks en el icono"""
        if lparam == win32con.WM_LBUTTONUP:
            self._show_flyout()
        elif lparam == win32con.WM_RBUTTONUP:
            self._show_context_menu()
        return 0
    
    def _on_command(self, hwnd, msg, wparam, lparam):
        """Maneja comandos del menú contextual"""
        cmd_id = win32gui.LOWORD(wparam)
        if cmd_id == 1023:
            self._show_flyout()
        elif cmd_id == 1024:
            self.quit()
        return 0
    
    def _show_flyout(self):
        """Muestra la ventana flyout"""
        if self.flyout_thread and self.flyout_thread.is_alive():
            self.flyout.close()
            return
        
        pos = win32gui.GetCursorPos()
        
        self.flyout_thread = threading.Thread(
            target=self.flyout.show,
            args=(pos[0], pos[1])
        )
        self.flyout_thread.daemon = True
        self.flyout_thread.start()
    
    def _show_context_menu(self):
        """Muestra el menú contextual (click derecho)"""
        menu = win32gui.CreatePopupMenu()
        win32gui.AppendMenu(menu, win32con.MF_STRING, 1023, "Abrir")
        win32gui.AppendMenu(menu, win32con.MF_SEPARATOR, 0, "")
        win32gui.AppendMenu(menu, win32con.MF_STRING, 1024, "Salir")
        
        pos = win32gui.GetCursorPos()
        win32gui.SetForegroundWindow(self.hwnd)
        win32gui.TrackPopupMenu(
            menu, win32con.TPM_LEFTALIGN,
            pos[0], pos[1], 0, self.hwnd, None
        )
        win32gui.PostMessage(self.hwnd, win32con.WM_NULL, 0, 0)
    
    def update_hover_text(self, text: str):
        """Actualiza el texto que aparece al pasar el mouse sobre el icono"""
        self.hover_text = text
        self._refresh_icon()
    
    def quit(self):
        """Cierra la aplicación"""
        win32gui.DestroyWindow(self.hwnd)
    
    def run(self):
        """Inicia el loop de mensajes"""
        print("\n" + "=" * 50)
        print(f"  {config.APP_NAME} v{config.APP_VERSION}")
        print("  Click izquierdo: Abrir panel")
        print("  Click derecho: Menú contextual")
        print("=" * 50 + "\n")
        
        win32gui.PumpMessages()
