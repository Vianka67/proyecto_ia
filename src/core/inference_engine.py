from typing import Set, Tuple
from core.knowledge_base import KnowledgeBase


class InferenceEngine:
    """
    Motor de inferencia que utiliza una base de conocimientos para deducir
    conclusiones a partir de un conjunto de hechos (síntomas), aplicando
    un enfoque de encadenamiento hacia adelante.
    """

    def __init__(self, knowledge_base: KnowledgeBase):
        """
        Inicializa el motor de inferencia.

        Args:
            knowledge_base (KnowledgeBase): La base de conocimientos que contiene las reglas.
        """
        self.kb = knowledge_base

    def diagnose(self, patient_symptoms: Set[str]) -> Tuple[str, str]:
        """
        Aplica el razonamiento para encontrar un diagnóstico basado en los síntomas.
        
        Encuentra todas las reglas que coinciden con los síntomas del paciente y
        selecciona la más específica (la que tiene más condiciones).

        Args:
            patient_symptoms (Set[str]): Un conjunto de síntomas del paciente.

        Returns:
            Tuple[str, str]: Una tupla que contiene el diagnóstico y la recomendación.
                             Si ninguna regla coincide, devuelve un resultado por defecto.
        """
        matching_rules = []
        for rule in self.kb.rules:
            if rule.evaluate(patient_symptoms):
                matching_rules.append(rule)

        if not matching_rules:
            # Si ninguna regla coincide después de verificar todas.
            default_conclusion = "Diagnóstico no determinado"
            default_recommendation = "No se pudo determinar una causa con los síntomas proporcionados. Se recomienda consultar a un médico para una evaluación profesional."
            return default_conclusion, default_recommendation

        # Encontrar la regla más específica (la que tiene más condiciones)
        best_rule = max(matching_rules, key=lambda r: len(r.conditions))
        
        return best_rule.conclusion, best_rule.recommendation

    def __repr__(self) -> str:
        """Representación en string del motor de inferencia para depuración."""
        return f"InferenceEngine(knowledge_base={self.kb})"