import customtkinter as ctk
from typing import Set, Dict, TYPE_CHECKING
from PIL import Image
import os

import config
from ui.controllers.patient_controller import PatientController

if TYPE_CHECKING:
    from ui.controllers.main_controller import MainController


class PatientFormView(ctk.CTkFrame):
    """
    Vista que contiene el formulario para registrar un nuevo paciente,
    incluyendo su nombre y la selección de síntomas.
    """

    def __init__(self, master: ctk.CTkFrame, main_controller: 'MainController'):
        """
        Inicializa la vista del formulario.

        Args:
            master (ctk.CTkFrame): El widget padre (en este caso, MainView).
            main_controller (MainController): El controlador principal de la aplicación.
        """
        super().__init__(master, fg_color="transparent")

        # --- Controlador ---
        self.controller = PatientController(self, main_controller)

        # --- Cargar Iconos ---
        # Usamos os.path.join para construir rutas de forma segura
        icon_path = os.path.join(config.PROJECT_ROOT, "assets", "icons")
        self.add_icon = ctk.CTkImage(Image.open(os.path.join(icon_path, "add_user.png")), size=(20, 20))
        self.load_icon = ctk.CTkImage(Image.open(os.path.join(icon_path, "load_users.png")), size=(20, 20))
        self.clear_icon = ctk.CTkImage(Image.open(os.path.join(icon_path, "clear.png")), size=(20, 20))

        # --- Layout ---
        self.pack_propagate(False) # Evita que el frame cambie de tamaño por su contenido
        self.grid_rowconfigure(3, weight=1) # Permite que el frame de síntomas se expanda
        self.grid_columnconfigure(0, weight=1)


        # --- Widgets del Formulario ---
        self.title_label = ctk.CTkLabel(self, text="Registrar Nuevo Paciente", font=ctk.CTkFont(size=18, weight="bold"))
        self.title_label.pack(pady=(0, 20), anchor="w")

        # Campo para el nombre del paciente
        self.name_label = ctk.CTkLabel(self, text="Nombre del Paciente:")
        self.name_label.pack(anchor="w")
        self.name_entry = ctk.CTkEntry(self, placeholder_text="Ej: Juan Pérez", height=35)
        self.name_entry.pack(fill="x", pady=(0, 15))

        # Lista de síntomas con checkboxes
        self.symptoms_label = ctk.CTkLabel(self, text="Seleccione los Síntomas:", font=ctk.CTkFont(weight="bold"))
        self.symptoms_label.pack(anchor="w")

        # Frame con scroll para los síntomas
        self.symptoms_frame = ctk.CTkScrollableFrame(self, height=250)
        self.symptoms_frame.pack(fill="x", expand=True)

        self.symptom_vars: Dict[str, ctk.StringVar] = {}
        for symptom in config.ALL_SYMPTOMS:
            var = ctk.StringVar(value="off")
            checkbox = ctk.CTkCheckBox(
                self.symptoms_frame,
                text=symptom.replace("_", " ").capitalize(),
                variable=var,
                onvalue=symptom,
                offvalue="off"
            )
            checkbox.pack(anchor="w", padx=10)
            self.symptom_vars[symptom] = var

        # --- Frame para los botones de acción ---
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.pack(fill="x", pady=(20, 0))
        self.button_frame.columnconfigure((0, 1, 2), weight=1)

        # Botón para cargar ejemplos
        self.load_button = ctk.CTkButton(self.button_frame, text="Cargar Ejemplos", image=self.load_icon,
                                         command=self.controller.main_controller.load_example_patients,
                                         fg_color="#585858", hover_color="#686868")
        self.load_button.grid(row=0, column=0, padx=(0, 5), sticky="ew")

        # Botón para agregar paciente
        self.add_button = ctk.CTkButton(self.button_frame, text="Agregar Paciente", image=self.add_icon, command=self.controller.add_patient, height=35)
        self.add_button.grid(row=0, column=1, columnspan=2, padx=(5, 0), sticky="ew")

        # Botón para limpiar la simulación
        self.clear_button = ctk.CTkButton(self, text="Limpiar Simulación", image=self.clear_icon,
                                          command=self.controller.main_controller.clear_simulation,
                                          fg_color="#E74C3C", hover_color="#C0392B")
        self.clear_button.pack(fill="x", pady=(10, 0))

        # --- Frame para la selección de planificador ---
        self.scheduler_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.scheduler_frame.pack(fill="x", pady=(20, 0), side="bottom")

        self.scheduler_label = ctk.CTkLabel(self.scheduler_frame, text="Algoritmo de Planificación:")
        self.scheduler_label.pack(side="left")

        self.scheduler_selector = ctk.CTkSegmentedButton(self.scheduler_frame, values=["FIFO", "Prioridad"], command=self.controller.main_controller.set_scheduler)
        self.scheduler_selector.pack(side="left", padx=(10, 0))
        self.scheduler_selector.set("FIFO") # Seleccionar FIFO por defecto

        # --- Frame para el cambio de tema ---
        self.theme_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.theme_frame.pack(side="bottom", fill="x", pady=(10, 0))

        self.theme_label = ctk.CTkLabel(self.theme_frame, text="Modo Oscuro:")
        self.theme_label.pack(side="left", padx=(0, 10))

        self.theme_switch = ctk.CTkSwitch(self.theme_frame, text="", command=self.toggle_theme, onvalue="Dark", offvalue="Light")
        self.theme_switch.pack(side="left")
        self.theme_switch.select() # Iniciar en modo oscuro

    def toggle_theme(self):
        """Cambia la apariencia de la aplicación entre modo claro y oscuro."""
        ctk.set_appearance_mode(self.theme_switch.get())

    def get_patient_name(self) -> str:
        """
        Devuelve el nombre del paciente introducido en el campo de texto.
        """
        return self.name_entry.get()

    def get_selected_symptoms(self) -> Set[str]:
        """
        Recopila y devuelve un conjunto con todos los síntomas seleccionados.
        """
        selected = set()
        for symptom, var in self.symptom_vars.items():
            if var.get() != "off":
                selected.add(symptom)
        return selected

    def clear_form(self):
        """
        Limpia el formulario después de que un paciente ha sido agregado.
        Resetea el campo de nombre y desmarca todos los checkboxes.
        """
        self.name_entry.delete(0, "end")
        for var in self.symptom_vars.values():
            var.set("off")