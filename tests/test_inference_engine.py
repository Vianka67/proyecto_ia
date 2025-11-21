import unittest
import sys
import os

# --- Configuración del Path ---
# Añadimos el directorio 'src' al path de Python para que pueda encontrar los módulos
# del proyecto (core, processes, etc.) desde el directorio 'tests'.
src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.insert(0, src_path)
from src.core.rule import Rule
from src.core.knowledge_base import KnowledgeBase
from src.core.inference_engine import InferenceEngine

class TestInferenceEngine(unittest.TestCase):
    """
    Pruebas unitarias para la clase InferenceEngine.

    Estas pruebas utilizan una base de conocimientos simulada (mock) para
    garantizar que los tests sean aislados y predecibles, sin depender
    de archivos externos.
    """

    def setUp(self):
        """
        Configura un entorno de prueba limpio antes de cada test.
        Crea una base de conocimientos y un motor de inferencia con reglas predefinidas.
        """
        kb = KnowledgeBase()
        
        # Definimos un conjunto de reglas para las pruebas. El orden es importante.
        kb.rules = [
            Rule(conditions=["fiebre", "tos"], conclusion="Gripe", recommendation="Descansar"),
            Rule(conditions=["estornudos"], conclusion="Resfrío", recommendation="Beber líquidos"),
            Rule(conditions=["fiebre", "tos", "dolor de cuerpo"], conclusion="Gripe Fuerte", recommendation="Consultar a un médico")
        ]
        
        self.engine = InferenceEngine(kb)

    def test_exact_symptom_match(self):
        """
        Prueba que el motor diagnostica correctamente cuando los síntomas coinciden exactamente con una regla.
        """
        symptoms = {"fiebre", "tos"}
        diagnosis, recommendation = self.engine.diagnose(symptoms)
        self.assertEqual(diagnosis, "Gripe")
        self.assertEqual(recommendation, "Descansar")

    def test_superset_of_symptoms_match(self):
        """
        Prueba que el motor diagnostica correctamente si el paciente tiene más síntomas de los requeridos por la regla.
        """
        symptoms = {"fiebre", "tos", "dolor de cabeza"}
        diagnosis, _ = self.engine.diagnose(symptoms)
        self.assertEqual(diagnosis, "Gripe")

    def test_no_matching_rule(self):
        """
        Prueba que el motor devuelve el diagnóstico por defecto cuando ningún síntoma coincide con una regla.
        """
        symptoms = {"dolor de cabeza", "mareos"}
        diagnosis, _ = self.engine.diagnose(symptoms)
        self.assertEqual(diagnosis, "Diagnóstico no determinado")

    def test_partial_match_is_not_enough(self):
        """
        Prueba que una coincidencia parcial de síntomas no es suficiente para activar una regla.
        """
        symptoms = {"fiebre"} # Coincide con una parte de la regla "Gripe", pero no toda.
        diagnosis, _ = self.engine.diagnose(symptoms)
        self.assertEqual(diagnosis, "Diagnóstico no determinado")

    def test_rule_priority_first_match_wins(self):
        """
        Prueba que el motor devuelve el diagnóstico de la primera regla que coincide,
        incluso si una regla posterior más específica también podría coincidir.
        """
        symptoms = {"fiebre", "tos", "dolor de cuerpo"}
        # Aunque los síntomas coinciden con "Gripe Fuerte", la regla "Gripe" está antes en la lista
        # y también se cumple, por lo que debe ser la elegida.
        diagnosis, _ = self.engine.diagnose(symptoms)
        self.assertEqual(diagnosis, "Gripe")

if __name__ == '__main__':
    unittest.main()