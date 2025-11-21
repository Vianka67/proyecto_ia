from typing import Set, Optional, TYPE_CHECKING
import json
import random

# Importaciones del núcleo lógico
from core.knowledge_base import KnowledgeBase
from core.inference_engine import InferenceEngine
from processes.process import MedicalProcess
from processes.scheduler_fifo import SchedulerFIFO
from processes.scheduler_priority import SchedulerPriority
import config

# Importar la instancia del logger configurado
from ui.utils.logger import log

# Evitar importación circular. MainView solo se usa para type hints.
if TYPE_CHECKING:
    from ui.views.main_view import MainView


class MainController:
    """
    Orquesta la interacción entre la interfaz de usuario (vistas) y la lógica
    del sistema (motor de inferencia, planificador de procesos).
    """

    def __init__(self, main_view: 'MainView'):
        """
        Inicializa el controlador.

        Args:
            main_view (MainView): La vista principal de la aplicación a la que este
                                  controlador está asociado.
        """
        self.main_view = main_view
        self.app = main_view.master  # Referencia a la ventana principal (AppWindow)
        self.diagnosis_timer_id: Optional[str] = None

        # 1. Inicializar la base de conocimientos y el motor de inferencia
        kb = KnowledgeBase()
        kb.load_from_json(config.RULES_FILE_PATH)
        self.inference_engine = InferenceEngine(kb)

        # 2. Inicializar el planificador de procesos
        self.schedulers = {
            "FIFO": SchedulerFIFO(),
            "Prioridad": SchedulerPriority()
        }
        self.scheduler = self.schedulers["FIFO"] # Iniciar con FIFO por defecto

    def add_patient(self, patient_name: str, symptoms: Set[str]):
        """
        Crea un nuevo proceso de paciente y lo añade al planificador.

        Args:
            patient_name (str): Nombre del paciente.
            symptoms (Set[str]): Conjunto de síntomas seleccionados.
        """
        # Crear un nuevo proceso médico (paciente)
        process = MedicalProcess(patient_name=patient_name, symptoms=symptoms)

        log.info(f"Nuevo proceso CREADO y ENCOLADO: {process.patient_name} (ID: {process.process_id[:8]})")

        # Añadir el proceso a la cola del planificador
        self.scheduler.add_process(process)

        # Actualizar la vista de la cola de procesos
        self.update_queue_display()

        # Iniciar el procesamiento de la cola si no está ya en marcha
        self.process_queue()

    def set_scheduler(self, scheduler_name: str):
        """
        Cambia el algoritmo de planificación activo.
        """
        if scheduler_name in self.schedulers:
            self.scheduler = self.schedulers[scheduler_name]
            log.info(f"Algoritmo de planificación cambiado a: {scheduler_name}")
            self.update_queue_display() # Actualizar la vista por si el orden cambia

    def clear_simulation(self):
        """
        Limpia toda la simulación, reiniciando las colas y la vista.
        """
        # 1. Cancelar cualquier diagnóstico programado para evitar errores
        if self.diagnosis_timer_id:
            self.app.after_cancel(self.diagnosis_timer_id)
            self.diagnosis_timer_id = None
            log.info("Diagnóstico en curso cancelado.")

        # 2. Reiniciar los planificadores a su estado inicial
        self.schedulers = {
            "FIFO": SchedulerFIFO(),
            "Prioridad": SchedulerPriority()
        }
        
        # 3. Restablecer la selección del planificador en la UI y en el controlador
        self.main_view.patient_form_view.scheduler_selector.set("FIFO")
        self.scheduler = self.schedulers["FIFO"]
        log.info("Simulación limpiada. Planificadores reiniciados.")
        self.update_queue_display()

    def load_example_patients(self):
        """
        Carga una muestra aleatoria de 30 pacientes desde el archivo JSON de ejemplos.
        """
        try:
            with open(config.EXAMPLE_PATIENTS_FILE_PATH, 'r', encoding='utf-8') as f:
                example_data = json.load(f)
            
            # Definir el número de ejemplos a cargar
            sample_size = 15
            if len(example_data) < sample_size:
                # Si hay menos de 30 ejemplos en el archivo, tomarlos todos
                patient_sample = example_data
            else:
                # Seleccionar una muestra aleatoria de 30 pacientes
                patient_sample = random.sample(example_data, sample_size)

            count = 0
            for patient_data in patient_sample:
                # Validar que los síntomas existan en la lista de síntomas conocidos
                valid_symptoms = {s for s in patient_data["symptoms"] if s in config.ALL_SYMPTOMS}
                if valid_symptoms:
                    self.add_patient(patient_data["patient_name"], valid_symptoms)
                    count += 1
            
            log.info(f"Se cargaron {count} pacientes de ejemplo aleatorios.")
            # No es necesario llamar a process_queue aquí porque add_patient ya lo hace.

        except FileNotFoundError:
            log.error(f"No se encontró el archivo de pacientes de ejemplo en: {config.EXAMPLE_PATIENTS_FILE_PATH}")
        except (json.JSONDecodeError, KeyError) as e:
            log.error(f"Error al leer o procesar el archivo de pacientes de ejemplo: {e}")

    def process_queue(self):
        """
        Gestiona el flujo de la cola de diagnóstico. Si no hay un paciente en
        ejecución, toma el siguiente de la cola y comienza su diagnóstico.
        """
        # Solo procesar si no hay nadie actualmente en ejecución
        if self.scheduler.running_process is None:
            next_process = self.scheduler.run_next_process()

            if next_process:
                log.info(f"Proceso INICIADO: {next_process.patient_name} (ID: {next_process.process_id[:8]}) pasa a estado EJECUTANDO.")
                # Si hay un siguiente paciente, actualizar la UI para mostrarlo como "Ejecutando"
                self.update_queue_display()
                # Simular el tiempo de diagnóstico y guardar el ID del temporizador
                self.diagnosis_timer_id = self.app.after(config.DIAGNOSIS_DELAY_MS, self._perform_diagnosis, next_process)

    def _perform_diagnosis(self, process: MedicalProcess):
        """
        Ejecuta el diagnóstico para un proceso y actualiza su estado.
        Este método es llamado después del retraso simulado.
        """
        # Usar el motor de inferencia para obtener el diagnóstico
        diagnosis, recommendation = self.inference_engine.diagnose(process.symptoms)

        # Guardar el resultado en el objeto del proceso
        process.set_diagnosis(diagnosis, recommendation)
        self.diagnosis_timer_id = None # El temporizador ha finalizado

        log.info(f"Proceso TERMINADO: {process.patient_name} (ID: {process.process_id[:8]}). Diagnóstico: {diagnosis}")

        # Marcar el proceso como terminado en el planificador
        self.scheduler.finish_current_process()

        # Actualizar la UI para reflejar el estado "Terminado" y el resultado
        self.update_queue_display()

        # Intentar procesar el siguiente paciente en la cola
        self.process_queue()

    def update_queue_display(self):
        """
        Pide a la vista de la cola que se actualice con la lista de procesos actual.
        """
        processes = self.scheduler.get_all_processes_view()
        self.main_view.queue_view.update_display(processes)