import unittest
import sys
import os

# --- Configuración del Path ---
# Añadimos el directorio 'src' al path de Python para que pueda encontrar los módulos
# del proyecto (core, processes, etc.) desde el directorio 'tests'.
src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.insert(0, src_path)

from src.processes.scheduler_fifo import SchedulerFIFO
from src.processes.process import MedicalProcess, ProcessState


class TestSchedulerFIFO(unittest.TestCase):
    """
    Pruebas unitarias para la clase SchedulerFIFO.
    """

    def setUp(self):
        """
        Configura un entorno de prueba limpio antes de cada test.
        Crea una instancia del planificador y varios procesos de paciente.
        """
        self.scheduler = SchedulerFIFO()
        self.p1 = MedicalProcess("Paciente A", {"fiebre"})
        self.p2 = MedicalProcess("Paciente B", {"tos"})
        self.p3 = MedicalProcess("Paciente C", {"dolor de cabeza"})

    def test_initial_state(self):
        """Prueba que el planificador se inicializa en un estado limpio."""
        self.assertEqual(len(self.scheduler._wait_queue), 0)
        self.assertIsNone(self.scheduler.running_process)
        self.assertEqual(len(self.scheduler.finished_processes), 0)

    def test_add_process(self):
        """Prueba que un proceso se añade correctamente a la cola de espera."""
        self.scheduler.add_process(self.p1)
        self.assertEqual(len(self.scheduler._wait_queue), 1)
        self.assertEqual(self.scheduler._wait_queue[0], self.p1)
        self.assertEqual(self.p1.state, ProcessState.EN_ESPERA)

    def test_run_next_process_with_items(self):
        """Prueba que se puede ejecutar el siguiente proceso de la cola."""
        self.scheduler.add_process(self.p1)
        running_process = self.scheduler.run_next_process()

        self.assertIsNotNone(running_process)
        self.assertEqual(running_process, self.p1)
        self.assertEqual(self.scheduler.running_process, self.p1)
        self.assertEqual(self.p1.state, ProcessState.EJECUTANDO)
        self.assertEqual(len(self.scheduler._wait_queue), 0)

    def test_run_next_process_on_empty_queue(self):
        """Prueba que no ocurre nada si se intenta ejecutar en una cola vacía."""
        running_process = self.scheduler.run_next_process()
        self.assertIsNone(running_process)
        self.assertIsNone(self.scheduler.running_process)

    def test_run_next_process_while_already_running(self):
        """Prueba que no se puede ejecutar un nuevo proceso si uno ya está en ejecución."""
        self.scheduler.add_process(self.p1)
        self.scheduler.add_process(self.p2)
        self.scheduler.run_next_process()  # p1 está ahora en ejecución

        # Intentar ejecutar el siguiente mientras p1 sigue activo
        second_attempt = self.scheduler.run_next_process()
        self.assertIsNone(second_attempt)
        self.assertEqual(self.scheduler.running_process, self.p1)
        self.assertEqual(len(self.scheduler._wait_queue), 1) # p2 sigue esperando

    def test_finish_current_process(self):
        """Prueba que un proceso en ejecución puede ser finalizado correctamente."""
        self.scheduler.add_process(self.p1)
        self.scheduler.run_next_process()
        self.scheduler.finish_current_process()

        self.assertIsNone(self.scheduler.running_process)
        self.assertEqual(len(self.scheduler.finished_processes), 1)
        self.assertEqual(self.scheduler.finished_processes[0], self.p1)
        self.assertEqual(self.p1.state, ProcessState.TERMINADO)

    def test_fifo_order(self):
        """Prueba que los procesos son atendidos en el orden en que llegaron (FIFO)."""
        self.scheduler.add_process(self.p1)
        self.scheduler.add_process(self.p2)

        # Primer proceso
        running1 = self.scheduler.run_next_process()
        self.assertEqual(running1, self.p1)
        self.scheduler.finish_current_process()

        # Segundo proceso
        running2 = self.scheduler.run_next_process()
        self.assertEqual(running2, self.p2)
        self.scheduler.finish_current_process()

        self.assertEqual(self.scheduler.finished_processes, [self.p1, self.p2])


if __name__ == '__main__':
    unittest.main()