# System Tray App

Aplicación de bandeja del sistema estilo OneDrive para Windows, construida con Python y pywin32.

## Características

- 🖥️ Icono en la bandeja del sistema (System Tray)
- 📋 Panel flotante (flyout) al hacer clic izquierdo
- 🎨 Interfaz oscura moderna estilo Windows 11
- 🔧 Arquitectura modular y fácil de extender
- ⚡ Menú contextual con clic derecho

## Requisitos

- Python 3.8+
- Windows 10/11

## Instalación

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

```bash
python app.py
```

- **Click izquierdo** en el icono: Abre el panel de opciones
- **Click derecho** en el icono: Menú contextual rápido
- **ESC** o click fuera: Cierra el panel

## Estructura del Proyecto

```
📁 app/
├── 📄 app.py              # Punto de entrada
├── 📄 config.py           # Configuración global
├── 📄 requirements.txt    # Dependencias
│
├── 📁 core/               # Lógica principal
│   ├── __init__.py
│   └── tray.py            # Sistema de bandeja
│
├── 📁 ui/                 # Interfaz de usuario
│   ├── __init__.py
│   ├── styles.py          # Temas y colores
│   ├── components.py      # Widgets reutilizables
│   └── flyout.py          # Ventana flotante
│
└── 📁 actions/            # Acciones del menú
    ├── __init__.py
    └── menu_actions.py    # Funciones personalizables
```

## Personalización

### Agregar opciones al menú

Edita `app.py` en la función `create_menu_items()`:

```python
MenuItem(
    icon="🔔",
    title="Mi Nueva Opción",
    description="Descripción de la opción",
    action=actions.mi_funcion
)
```

### Implementar acciones

Edita `actions/menu_actions.py`:

```python
def mi_funcion(self):
    """Mi nueva acción"""
    print("Ejecutando mi función...")
    # Tu código aquí
```

### Cambiar tema

En `ui/styles.py` puedes modificar los colores o usar `LightTheme`:

```python
# En app.py
from ui import LightTheme

app = SystemTrayApp(
    ...
    theme=LightTheme
)
```

### Configuración

Edita `config.py` para cambiar:

- `APP_NAME` - Nombre de la aplicación
- `APP_VERSION` - Versión
- `FLYOUT_WIDTH` / `FLYOUT_HEIGHT` - Tamaño del panel

## Icono personalizado

Coloca un archivo `icon.ico` en la raíz del proyecto. Si no existe, se usará el icono por defecto de Windows.

## Dependencias

- `pywin32` - API de Windows
- `bleak` - Bluetooth Low Energy (opcional)

## Licencia

MIT
