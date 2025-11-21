import customtkinter as ctk

from processes.process import MedicalProcess, ProcessState


class PatientListWidget(ctk.CTkFrame):
    """
    Un widget reutilizable que representa a un único paciente (proceso) en la UI.
    Muestra el nombre, estado y, si está disponible, el diagnóstico y recomendación.
    """

    def __init__(self, master: ctk.CTkFrame, process: MedicalProcess):
        """
        Inicializa el widget para un paciente específico.

        Args:
            master (ctk.CTkFrame): El widget padre donde se mostrará este widget.
            process (MedicalProcess): El objeto de proceso del paciente a mostrar.
        """
        
        # --- Definición de colores por estado ---
        state_colors = {
            ProcessState.EJECUTANDO: ("#3498db", "Ejecutando..."),
            ProcessState.EN_ESPERA: ("#95a5a6", "En Espera"),
            ProcessState.TERMINADO: ("#2ecc71", "Terminado")
        }
        border_color, state_text = state_colors.get(process.state, ("#7f8c8d", "Desconocido"))

        # --- Inicialización del Frame principal ---
        super().__init__(master, border_width=2, border_color=border_color)

        # --- Fila superior con nombre y estado ---
        top_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_frame.pack(fill="x", padx=10, pady=5)
        
        name_label = ctk.CTkLabel(top_frame, text=process.patient_name, font=ctk.CTkFont(weight="bold"))
        name_label.pack(side="left")
        
        state_label = ctk.CTkLabel(top_frame, text=state_text, font=ctk.CTkFont(weight="bold"), text_color=border_color)
        state_label.pack(side="right")

        # --- Mostrar diagnóstico si el proceso ha terminado ---
        if process.state == ProcessState.TERMINADO and process.diagnosis:
            # Separador visual
            ctk.CTkFrame(self, height=1, fg_color="gray").pack(fill="x", padx=10, pady=(0, 5))
            
            # Frame para el contenido del diagnóstico
            diag_frame = ctk.CTkFrame(self, fg_color="transparent")
            diag_frame.pack(fill="x", padx=10, pady=(0, 10))
            
            # Configuración del grid para alinear títulos y valores
            diag_frame.columnconfigure(1, weight=1)

            diag_title = ctk.CTkLabel(diag_frame, text="Diagnóstico: ", font=ctk.CTkFont(weight="bold"))
            diag_title.grid(row=0, column=0, sticky="nw")
            diag_value = ctk.CTkLabel(diag_frame, text=process.diagnosis, wraplength=450, justify="left")
            diag_value.grid(row=0, column=1, sticky="nw")

            reco_title = ctk.CTkLabel(diag_frame, text="Recomendación: ", font=ctk.CTkFont(weight="bold"))
            reco_title.grid(row=1, column=0, sticky="nw", pady=(5,0))
            reco_value = ctk.CTkLabel(diag_frame, text=process.recommendation, wraplength=450, justify="left")
            reco_value.grid(row=1, column=1, sticky="nw", pady=(5,0))