import customtkinter as ctk
from typing import List

from processes.process import MedicalProcess, ProcessState
# Importamos el widget reutilizable para mostrar cada paciente
from ui.widgets.patient_list_widget import PatientListWidget

class QueueView(ctk.CTkFrame):
    """
    Vista que muestra la lista de procesos (pacientes), incluyendo el que está
    en ejecución, los que están en espera y los que han terminado.
    """

    def __init__(self, master: ctk.CTkFrame):
        """
        Inicializa la vista de la cola de procesos.

        Args:
            master (ctk.CTkFrame): El widget padre (MainView).
        """
        super().__init__(master, fg_color="transparent")

        self.title_label = ctk.CTkLabel(self, text="Cola de Atención de Pacientes", font=ctk.CTkFont(size=18, weight="bold"))
        self.title_label.pack(pady=(0, 20), anchor="w")

        # Frame con scroll para la lista de pacientes
        self.process_list_frame = ctk.CTkScrollableFrame(self)
        self.process_list_frame.pack(fill="both", expand=True)

        # Lista para mantener una referencia a los widgets de los pacientes
        self._process_widgets = []

    def update_display(self, processes: List[MedicalProcess]):
        """
        Limpia y vuelve a dibujar la lista completa de procesos.

        Args:
            processes (List[MedicalProcess]): La lista actualizada de procesos
                                               del planificador.
        """
        # Limpiar widgets antiguos
        for widget in self._process_widgets:
            widget.destroy()
        self._process_widgets.clear()

        # Crear y añadir nuevos widgets para cada proceso
        if not processes:
            no_patients_label = ctk.CTkLabel(self.process_list_frame, text="No hay pacientes en el sistema.", text_color="gray")
            no_patients_label.pack(pady=10)
            self._process_widgets.append(no_patients_label)
        else:
            for process in processes:
                # Usamos el widget especializado en lugar de crear la lógica aquí
                process_widget = PatientListWidget(master=self.process_list_frame, process=process)
                process_widget.pack(fill="x", padx=5, pady=5)
                self._process_widgets.append(process_widget)