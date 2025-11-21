import sys
import os

# Añadir el directorio 'src' al path para permitir importaciones absolutas
# Esto asegura que el script pueda encontrar los módulos en las carpetas 'core', 'ui', etc.
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.app_window import AppWindow

def main():
    """Punto de entrada principal para la aplicación."""
    # 1. Crear una instancia de la ventana principal de la aplicación.
    app = AppWindow()
    
    # 2. Iniciar el bucle de eventos de la interfaz gráfica.
    #    Esto mantiene la ventana abierta y receptiva a las acciones del usuario.
    app.mainloop()

if __name__ == "__main__":
    # Este bloque se asegura de que la función main() solo se ejecute
    # cuando este archivo es el script principal que se está corriendo.
    main()
