import heapq
from typing import List, Optional
from processes.process import MedicalProcess


class SchedulerPriority:
    """
    Planificador de procesos que implementa una política basada en prioridad.

    Utiliza una cola de prioridad (min-heap) para gestionar los procesos,
    asegurando que los procesos con mayor urgencia (menor valor de prioridad)
    sean atendidos primero.
    """

    def __init__(self):
        """
        Inicializa el planificador con una cola de prioridad vacía.
        """
        self._wait_queue: List[tuple[int, str, MedicalProcess]] = []
        self.running_process: Optional[MedicalProcess] = None
        self.finished_processes: List[MedicalProcess] = []

    def add_process(self, process: MedicalProcess):
        """
        Añade un nuevo proceso a la cola de prioridad.

        Args:
            process (MedicalProcess): El proceso (paciente) a encolar.
        """
        # heapq es un min-heap, por lo que el valor más bajo sale primero.
        # Usamos la prioridad del proceso. El ID del proceso se usa como desempate
        # para mantener un orden estable si las prioridades son iguales.
        heap_entry = (process.priority, process.process_id, process)
        heapq.heappush(self._wait_queue, heap_entry)

    def run_next_process(self) -> Optional[MedicalProcess]:
        """
        Obtiene el proceso de mayor prioridad de la cola y lo marca como 'Ejecutando'.

        Returns:
            Optional[MedicalProcess]: El proceso que acaba de empezar a ejecutarse.
        """
        if self.running_process is None and self._wait_queue:
            # heappop saca el elemento con la prioridad más baja (más urgente)
            _, _, next_process = heapq.heappop(self._wait_queue)
            next_process.set_as_running()
            self.running_process = next_process
            return self.running_process
        return None

    def finish_current_process(self):
        """
        Marca el proceso actualmente en ejecución como 'Terminado' y lo mueve
        a la lista de procesos finalizados.
        """
        if self.running_process:
            self.running_process.set_as_finished()
            self.finished_processes.append(self.running_process)
            self.running_process = None

    def get_all_processes_view(self) -> List[MedicalProcess]:
        """
        Devuelve una vista unificada de todos los procesos en el sistema.
        """
        view = []
        if self.running_process:
            view.append(self.running_process)
        
        # Para la vista, ordenamos la cola de espera para que sea legible
        # Extraemos solo el objeto del proceso de la tupla del heap
        waiting_list = sorted([item[2] for item in self._wait_queue], key=lambda p: p.priority)
        view.extend(waiting_list)
        
        view.extend(self.finished_processes)
        return view

    def __repr__(self) -> str:
        """Representación en string del estado del planificador."""
        return (f"SchedulerPriority(waiting={len(self._wait_queue)}, "
                f"running={1 if self.running_process else 0}, "
                f"finished={len(self.finished_processes)})")