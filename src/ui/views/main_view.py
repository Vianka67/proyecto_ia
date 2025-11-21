import customtkinter as ctk
from typing import TYPE_CHECKING

# Importaciones de las vistas y controladores
from ui.views.patient_form_view import PatientFormView
from ui.views.queue_view import QueueView
from ui.controllers.main_controller import MainController

if TYPE_CHECKING:
    from ui.app_window import AppWindow


class MainView(ctk.CTkFrame):
    """
    Vista principal que contiene y organiza todos los demás componentes de la UI.
    Actúa como el contenedor para el formulario de paciente y la cola de procesos.
    """

    def __init__(self, master: 'AppWindow'):
        """
        Inicializa la vista principal.

        Args:
            master (AppWindow): La ventana principal de la aplicación.
        """
        super().__init__(master)

        # --- Configuración del Grid Layout ---
        # Divide la pantalla en dos columnas:
        # Columna 0 para el formulario (peso 1)
        # Columna 1 para la cola de procesos (peso 2, será más ancha)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        # --- Inicialización del Controlador Principal ---
        # El controlador necesita una referencia a la vista para poder actualizarla.
        self.controller = MainController(self)

        # --- Creación de las Vistas Secundarias ---
        # 1. Vista del formulario del paciente (columna izquierda)
        self.patient_form_view = PatientFormView(master=self, main_controller=self.controller)
        self.patient_form_view.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # 2. Vista de la cola de procesos (columna derecha)
        self.queue_view = QueueView(master=self)
        self.queue_view.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="nsew")