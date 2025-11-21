import customtkinter as ctk

from ui.views.main_view import MainView

class AppWindow(ctk.CTk):
    """
    Ventana principal de la aplicación que actúa como contenedor central
    para todas las vistas y controladores.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # --- Configuración de la ventana ---
        self.title("Sistema Experto Médico con Gestión de Procesos")
        self.geometry("1100x700")
        self.minsize(800, 600)

        # --- Configuración del tema ---
        # Opciones: "System" (default), "Dark", "Light"
        ctk.set_appearance_mode("Dark") 
        # Opciones: "blue", "green", "dark-blue" (default)
        ctk.set_default_color_theme("dark-blue")

        # --- Cargar la vista principal ---
        # Se crea una instancia de MainView y se empaqueta para que ocupe toda la ventana.
        self.main_view = MainView(master=self)
        self.main_view.pack(fill="both", expand=True, padx=0, pady=0)