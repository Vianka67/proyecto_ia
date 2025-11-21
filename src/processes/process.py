import uuid
from enum import Enum
from typing import Set, Optional
import config


class ProcessState(Enum):
    """
    Define los posibles estados de un proceso (paciente) en el sistema,
    simulando los estados de un proceso en un sistema operativo.
    """
    EN_ESPERA = "En Espera"
    EJECUTANDO = "Ejecutando"
    TERMINADO = "Terminado"


class MedicalProcess:
    """
    Representa a un paciente como un proceso gestionable por el planificador.

    Cada proceso tiene un ID único, un estado, los síntomas del paciente y,
    eventualmente, un diagnóstico y una recomendación.
    """

    def __init__(self, patient_name: str, symptoms: Set[str]):
        """
        Inicializa un nuevo proceso médico.

        Args:
            patient_name (str): El nombre del paciente.
            symptoms (Set[str]): Un conjunto de los síntomas del paciente.
        """
        self.process_id: str = str(uuid.uuid4())  # ID único para cada proceso
        self.patient_name: str = patient_name
        self.symptoms: Set[str] = symptoms
        self.state: ProcessState = ProcessState.EN_ESPERA
        self.priority: int = self._calculate_priority()
        self.diagnosis: Optional[str] = None
        self.recommendation: Optional[str] = None

    def set_as_running(self):
        """Cambia el estado del proceso a EJECUTANDO."""
        self.state = ProcessState.EJECUTANDO

    def set_as_finished(self):
        """Cambia el estado del proceso a TERMINADO."""
        self.state = ProcessState.TERMINADO

    def set_diagnosis(self, diagnosis: str, recommendation: str):
        """
        Almacena el resultado del diagnóstico en el proceso.

        Args:
            diagnosis (str): El diagnóstico determinado por el motor de inferencia.
            recommendation (str): La recomendación asociada.
        """
        self.diagnosis = diagnosis
        self.recommendation = recommendation

    def _calculate_priority(self) -> int:
        """
        Calcula la prioridad del proceso basándose en sus síntomas.
        Una prioridad más baja significa mayor urgencia (ej. 1 es más urgente que 10).
        """
        # Si algún síntoma del paciente está en la lista de síntomas críticos
        if any(symptom in config.CRITICAL_SYMPTOMS for symptom in self.symptoms):
            return 1  # Prioridad máxima
        
        # Prioridad normal para el resto
        return 10

    def __repr__(self) -> str:
        """
        Representación en string del proceso para facilitar la depuración y visualización.
        """
        return (f"Process(ID={self.process_id[:8]}, Name='{self.patient_name}', "
                f"State='{self.state.value}', Priority={self.priority})")