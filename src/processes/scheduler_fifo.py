from collections import deque
from typing import List, Optional, Deque
from processes.process import MedicalProcess


class SchedulerFIFO:
    """
    Planificador de procesos que implementa la política FIFO (First-In, First-Out).

    Gestiona una cola de procesos (pacientes) en espera y controla cuál es el
    proceso que se está ejecutando actualmente.
    """

    def __init__(self):
        """
        Inicializa el planificador con una cola de espera vacía.
        """
        self._wait_queue: Deque[MedicalProcess] = deque()
        self.running_process: Optional[MedicalProcess] = None
        self.finished_processes: List[MedicalProcess] = []

    def add_process(self, process: MedicalProcess):
        """
        Añade un nuevo proceso a la cola de espera.

        Args:
            process (MedicalProcess): El proceso (paciente) a encolar.
        """
        self._wait_queue.append(process)

    def run_next_process(self) -> Optional[MedicalProcess]:
        """
        Obtiene el siguiente proceso de la cola y lo marca como 'Ejecutando'.

        Si ya hay un proceso en ejecución, no hace nada. Si la cola está vacía,
        tampoco hace nada.

        Returns:
            Optional[MedicalProcess]: El proceso que acaba de empezar a ejecutarse,
                                      o None si no se pudo iniciar uno nuevo.
        """
        if self.running_process is None and self._wait_queue:
            next_process = self._wait_queue.popleft()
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
        Devuelve una vista unificada de todos los procesos en el sistema:
        el que está en ejecución, los que están en espera y los terminados.
        El orden es importante para la visualización en la UI.
        """
        view = []
        if self.running_process:
            view.append(self.running_process)
        view.extend(list(self._wait_queue))
        view.extend(self.finished_processes)
        return view

    def __repr__(self) -> str:
        """Representación en string del estado del planificador."""
        return (f"SchedulerFIFO(waiting={len(self._wait_queue)}, "
                f"running={1 if self.running_process else 0}, "
                f"finished={len(self.finished_processes)})")