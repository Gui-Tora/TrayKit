"""
Ventana Flyout - Panel flotante estilo OneDrive
"""

import tkinter as tk
from typing import Callable, List, Optional

from .styles import Theme
from .components import MenuItem, MenuItemWidget
import config


class FlyoutWindow:
    """Ventana flotante que aparece al hacer clic en el tray icon"""
    
    def __init__(
        self,
        title: str = config.APP_NAME,
        subtitle: str = "Sistema activo",
        menu_items: List[MenuItem] = None,
        theme: Theme = Theme,
        on_quit: Callable = None
    ):
        self.title = title
        self.subtitle = subtitle
        self.menu_items = menu_items or []
        self.theme = theme
        self.on_quit = on_quit
        
        self.window: Optional[tk.Tk] = None
        self.is_visible = False
    
    def show(self, x: int, y: int):
        """Muestra la ventana flyout en la posición dada"""
        if self.window is not None:
            self.close()
            return
        
        self._create_window(x, y)
    
    def _create_window(self, x: int, y: int):
        """Crea y configura la ventana"""
        self.window = tk.Tk()
        self.window.title("")
        
        # Calcular posición
        pos_x = x - config.FLYOUT_WIDTH // 2
        pos_y = y - config.FLYOUT_HEIGHT - 10
        
        # Asegurar que no se salga de la pantalla
        pos_x = max(10, pos_x)
        pos_y = max(10, pos_y)
        
        self.window.geometry(
            f"{config.FLYOUT_WIDTH}x{config.FLYOUT_HEIGHT}+{pos_x}+{pos_y}"
        )
        
        # Estilo de ventana sin bordes
        self.window.overrideredirect(True)
        self.window.attributes('-topmost', True)
        self.window.configure(bg=self.theme.BG_PRIMARY)
        
        # Construir UI
        self._build_ui()
        
        # Eventos
        self.window.bind('<FocusOut>', self._on_focus_out)
        self.window.bind('<Escape>', lambda e: self.close())
        
        self.is_visible = True
        self.window.focus_force()
        self.window.mainloop()
    
    def _build_ui(self):
        """Construye la interfaz de usuario"""
        # Frame principal con borde
        main_frame = tk.Frame(
            self.window,
            bg=self.theme.BG_PRIMARY,
            highlightbackground=self.theme.BORDER,
            highlightthickness=1
        )
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        self._build_header(main_frame)
        
        # Separador
        self._create_separator(main_frame)
        
        # Contenido (menú)
        self._build_content(main_frame)
        
        # Separador inferior
        self._create_separator(main_frame)
        
        # Footer
        self._build_footer(main_frame)
    
    def _build_header(self, parent):
        """Construye el header"""
        header = tk.Frame(parent, bg=self.theme.BG_PRIMARY, height=60)
        header.pack(fill=tk.X, padx=15, pady=(15, 5))
        header.pack_propagate(False)
        
        # Título
        tk.Label(
            header,
            text=self.title,
            font=(self.theme.FONT_FAMILY, self.theme.FONT_SIZE_TITLE, "bold"),
            bg=self.theme.BG_PRIMARY,
            fg=self.theme.FG_PRIMARY
        ).pack(anchor="w")
        
        # Subtítulo
        tk.Label(
            header,
            text=self.subtitle,
            font=(self.theme.FONT_FAMILY, self.theme.FONT_SIZE_SMALL),
            bg=self.theme.BG_PRIMARY,
            fg=self.theme.FG_SECONDARY
        ).pack(anchor="w")
    
    def _build_content(self, parent):
        """Construye el área de contenido con los ítems del menú"""
        content = tk.Frame(parent, bg=self.theme.BG_PRIMARY)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        for item in self.menu_items:
            MenuItemWidget(content, item, self.theme, self._on_menu_item_click)
    
    def _build_footer(self, parent):
        """Construye el footer con botones"""
        footer = tk.Frame(parent, bg=self.theme.BG_PRIMARY, height=50)
        footer.pack(fill=tk.X, padx=15, pady=(5, 15))
        
        # Botón Cerrar aplicación
        tk.Button(
            footer,
            text="Cerrar aplicación",
            font=(self.theme.FONT_FAMILY, self.theme.FONT_SIZE_SMALL),
            bg=self.theme.DANGER,
            fg="white",
            activebackground=self.theme.DANGER_HOVER,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self._on_quit_click
        ).pack(side=tk.RIGHT, padx=5)
        
        # Botón Ocultar
        tk.Button(
            footer,
            text="Ocultar",
            font=(self.theme.FONT_FAMILY, self.theme.FONT_SIZE_SMALL),
            bg=self.theme.BG_SECONDARY,
            fg="white",
            activebackground=self.theme.BG_HOVER,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.close
        ).pack(side=tk.RIGHT, padx=5)
    
    def _create_separator(self, parent):
        """Crea una línea separadora"""
        tk.Frame(
            parent,
            bg=self.theme.BORDER,
            height=1
        ).pack(fill=tk.X, padx=15, pady=10)
    
    def _on_menu_item_click(self, item: MenuItem):
        """Maneja el clic en un ítem del menú"""
        self.close()
        if item.action:
            item.action()
    
    def _on_quit_click(self):
        """Maneja el clic en cerrar aplicación"""
        self.close()
        if self.on_quit:
            self.on_quit()
    
    def _on_focus_out(self, event):
        """Cierra la ventana cuando pierde el foco"""
        if self.window:
            self.window.after(100, self._check_focus)
    
    def _check_focus(self):
        """Verifica si la ventana aún tiene foco"""
        if self.window:
            try:
                if not self.window.focus_get():
                    self.close()
            except:
                pass
    
    def close(self):
        """Cierra la ventana flyout"""
        if self.window:
            self.is_visible = False
            self.window.quit()
            self.window.destroy()
            self.window = None
