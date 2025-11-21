from typing import List, Set


class Rule:
    """
    Representa una regla de inferencia en la base de conocimientos.

    Una regla consiste en un conjunto de condiciones (síntomas) que, si se cumplen,
    llevan a una conclusión (diagnóstico) y una recomendación asociada.
    """

    def __init__(self, conditions: List[str], conclusion: str, recommendation: str):
        """
        Inicializa una nueva regla.

        Args:
            conditions (List[str]): Una lista de síntomas que deben estar presentes.
            conclusion (str): El diagnóstico a inferir si las condiciones se cumplen.
            recommendation (str): La recomendación a seguir para el diagnóstico.
        """
        if not conditions:
            raise ValueError("Una regla debe tener al menos una condición.")

        # Usamos un conjunto para las condiciones para una evaluación de pertenencia más eficiente.
        self.conditions: Set[str] = set(conditions)
        self.conclusion: str = conclusion
        self.recommendation: str = recommendation

    def evaluate(self, patient_symptoms: Set[str]) -> bool:
        """
        Evalúa si los síntomas de un paciente cumplen con todas las condiciones de esta regla.

        Args:
            patient_symptoms (Set[str]): Un conjunto de los síntomas presentados por el paciente.

        Returns:
            bool: True si todas las condiciones de la regla están en los síntomas del paciente, False en caso contrario.
        """
        return self.conditions.issubset(patient_symptoms)

    def __repr__(self) -> str:
        """Representación en string de la regla para facilitar la depuración."""
        return f"Rule(IF {list(self.conditions)} THEN '{self.conclusion}')"