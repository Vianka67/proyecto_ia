from typing import TYPE_CHECKING
import tkinter.messagebox as messagebox

# Usamos TYPE_CHECKING para evitar importaciones circulares, ya que los
# controladores y las vistas a menudo se referencian mutuamente.
if TYPE_CHECKING:
    from ui.views.patient_form_view import PatientFormView
    from ui.controllers.main_controller import MainController


class PatientController:
    """
    Controlador para la vista del formulario del paciente.

    Gestiona la lógica de validación de la entrada del usuario y la comunicación
    con el controlador principal para agregar un nuevo paciente.
    """

    def __init__(self, view: 'PatientFormView', main_controller: 'MainController'):
        """
        Inicializa el controlador del formulario del paciente.

        Args:
            view (PatientFormView): La vista del formulario que este controlador maneja.
            main_controller (MainController): El controlador principal de la aplicación.
        """
        self.view = view
        self.main_controller = main_controller

    def add_patient(self):
        """
        Se ejecuta cuando el usuario hace clic en el botón "Agregar Paciente".

        Valida los datos del formulario, y si son correctos, le pide al
        controlador principal que cree y encole al nuevo paciente.
        """
        # 1. Obtener datos de la vista
        patient_name = self.view.get_patient_name().strip()
        selected_symptoms = self.view.get_selected_symptoms()

        # 2. Validar los datos de entrada
        if not patient_name:
            messagebox.showerror("Error de Validación", "Por favor, ingrese el nombre del paciente.")
            return

        if not selected_symptoms:
            messagebox.showerror("Error de Validación", "Por favor, seleccione al menos un síntoma.")
            return

        # 3. Si la validación es exitosa, pasar los datos al controlador principal
        self.main_controller.add_patient(patient_name, selected_symptoms)

        # 4. Limpiar el formulario para el siguiente ingreso
        self.view.clear_form()
        messagebox.showinfo("Éxito", f"Paciente '{patient_name}' agregado a la cola de atención.")