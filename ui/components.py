"""
Componentes reutilizables de UI
"""

import tkinter as tk
from dataclasses import dataclass
from typing import Callable, Optional

from .styles import Theme


@dataclass
class MenuItem:
    """Representa un ítem del menú"""
    icon: str
    title: str
    description: str
    action: Callable
    enabled: bool = True


class HoverButton(tk.Button):
    """Botón con efecto hover"""
    
    def __init__(self, master, theme: Theme = Theme, **kwargs):
        self.theme = theme
        self.default_bg = kwargs.get('bg', theme.BG_SECONDARY)
        self.hover_bg = kwargs.get('activebackground', theme.BG_HOVER)
        
        super().__init__(master, **kwargs)
        
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)
    
    def _on_enter(self, event):
        self.configure(bg=self.hover_bg)
    
    def _on_leave(self, event):
        self.configure(bg=self.default_bg)


class MenuItemWidget:
    """Widget para mostrar un ítem del menú con hover effect"""
    
    def __init__(self, parent, item: MenuItem, theme: Theme, on_click: Callable):
        self.theme = theme
        self.item = item
        self.on_click = on_click
        self.widgets = []
        
        # Frame contenedor
        self.frame = tk.Frame(parent, bg=theme.BG_PRIMARY, cursor="hand2")
        self.frame.pack(fill=tk.X, pady=2)
        
        # Frame interno
        self.inner = tk.Frame(self.frame, bg=theme.BG_PRIMARY)
        self.inner.pack(fill=tk.X, padx=10, pady=8)
        
        # Icono
        self.icon_label = tk.Label(
            self.inner, 
            text=item.icon,
            font=(theme.FONT_FAMILY_EMOJI, theme.FONT_SIZE_ICON),
            bg=theme.BG_PRIMARY, 
            fg=theme.FG_PRIMARY
        )
        self.icon_label.pack(side=tk.LEFT, padx=(0, 12))
        
        # Frame de texto
        self.text_frame = tk.Frame(self.inner, bg=theme.BG_PRIMARY)
        self.text_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Título
        self.title_label = tk.Label(
            self.text_frame,
            text=item.title,
            font=(theme.FONT_FAMILY, theme.FONT_SIZE_NORMAL),
            bg=theme.BG_PRIMARY,
            fg=theme.FG_PRIMARY,
            anchor="w"
        )
        self.title_label.pack(fill=tk.X)
        
        # Descripción
        self.desc_label = tk.Label(
            self.text_frame,
            text=item.description,
            font=(theme.FONT_FAMILY, theme.FONT_SIZE_SMALL),
            bg=theme.BG_PRIMARY,
            fg=theme.FG_SECONDARY,
            anchor="w"
        )
        self.desc_label.pack(fill=tk.X)
        
        # Guardar widgets para hover
        self.widgets = [
            self.frame, self.inner, self.icon_label,
            self.text_frame, self.title_label, self.desc_label
        ]
        
        # Bind eventos
        for widget in self.widgets:
            widget.bind('<Enter>', self._on_enter)
            widget.bind('<Leave>', self._on_leave)
            widget.bind('<Button-1>', self._on_click)
    
    def _on_enter(self, event):
        for widget in self.widgets:
            widget.configure(bg=self.theme.BG_HOVER)
    
    def _on_leave(self, event):
        for widget in self.widgets:
            widget.configure(bg=self.theme.BG_PRIMARY)
    
    def _on_click(self, event):
        if self.item.enabled:
            self.on_click(self.item)
