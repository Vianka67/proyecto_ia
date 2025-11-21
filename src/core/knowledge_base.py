import json
from typing import List
from core.rule import Rule


class KnowledgeBase:
    """
    Gestiona la carga y el acceso a un conjunto de reglas de inferencia
    desde un archivo de origen (por ejemplo, JSON).
    """

    def __init__(self):
        """Inicializa la base de conocimientos con una lista vacía de reglas."""
        self.rules: List[Rule] = []

    def load_from_json(self, file_path: str):
        """
        Carga las reglas desde un archivo JSON y las almacena en la base de conocimientos.

        Cada regla en el JSON debe tener las claves 'conditions', 'conclusion' y 'recommendation'.

        Args:
            file_path (str): La ruta al archivo JSON que contiene las reglas.

        Raises:
            FileNotFoundError: Si el archivo no se encuentra en la ruta especificada.
            ValueError: Si el formato del JSON es inválido o a una regla le faltan claves.
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            if not isinstance(data, list):
                raise ValueError("El archivo JSON debe contener una lista de reglas.")

            for rule_data in data:
                rule = Rule(
                    conditions=rule_data['conditions'],
                    conclusion=rule_data['conclusion'],
                    recommendation=rule_data['recommendation']
                )
                self.rules.append(rule)
        except FileNotFoundError:
            raise FileNotFoundError(f"Error: No se encontró el archivo de reglas en '{file_path}'.")
        except (json.JSONDecodeError, KeyError) as e:
            raise ValueError(f"Error al procesar el archivo de reglas '{file_path}': {e}")

    def __repr__(self) -> str:
        """Representación en string que muestra el número de reglas cargadas."""
        return f"KnowledgeBase(rules_loaded={len(self.rules)})"