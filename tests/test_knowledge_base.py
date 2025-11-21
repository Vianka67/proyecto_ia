import unittest
import sys
import os
import json
import tempfile
import shutil

# --- Configuración del Path ---
# Añadimos el directorio 'src' al path de Python para que pueda encontrar los módulos
# del proyecto (core, processes, etc.) desde el directorio 'tests'.
src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.insert(0, src_path)

from src.core.knowledge_base import KnowledgeBase
from src.core.rule import Rule


class TestKnowledgeBase(unittest.TestCase):
    """
    Pruebas unitarias para la clase KnowledgeBase.
    """

    def setUp(self):
        """
        Configura un directorio temporal con archivos JSON simulados para las pruebas.
        Este método se ejecuta antes de cada test.
        """
        self.test_dir = tempfile.mkdtemp()
        self.kb = KnowledgeBase()

        # Crear un archivo de reglas válido
        self.valid_rules_path = os.path.join(self.test_dir, "valid_rules.json")
        valid_data = [
            {"conditions": ["fiebre", "tos"], "conclusion": "Gripe", "recommendation": "Descansar"},
            {"conditions": ["estornudos"], "conclusion": "Resfrío", "recommendation": "Beber líquidos"}
        ]
        with open(self.valid_rules_path, 'w', encoding='utf-8') as f:
            json.dump(valid_data, f)

        # Crear un archivo JSON malformado
        self.invalid_json_path = os.path.join(self.test_dir, "invalid.json")
        with open(self.invalid_json_path, 'w', encoding='utf-8') as f:
            f.write('[{"conditions": ["fiebre"]')

        # Crear un archivo con una clave faltante en una regla
        self.missing_key_path = os.path.join(self.test_dir, "missing_key.json")
        missing_key_data = [{"conditions": ["fiebre"], "recommendation": "Tomar agua"}]
        with open(self.missing_key_path, 'w', encoding='utf-8') as f:
            json.dump(missing_key_data, f)

    def tearDown(self):
        """
        Limpia el directorio temporal después de que cada test se completa.
        """
        shutil.rmtree(self.test_dir)

    def test_load_from_json_success(self):
        """
        Prueba la carga exitosa desde un archivo JSON válido.
        """
        self.kb.load_from_json(self.valid_rules_path)
        self.assertEqual(len(self.kb.rules), 2)
        self.assertIsInstance(self.kb.rules[0], Rule)
        self.assertEqual(self.kb.rules[0].conclusion, "Gripe")
        self.assertEqual(self.kb.rules[1].conclusion, "Resfrío")

    def test_load_file_not_found(self):
        """
        Prueba que se lanza FileNotFoundError si el archivo no existe.
        """
        non_existent_path = os.path.join(self.test_dir, "no_existe.json")
        with self.assertRaises(FileNotFoundError):
            self.kb.load_from_json(non_existent_path)

    def test_load_invalid_json_format(self):
        """
        Prueba que se lanza ValueError si el JSON está malformado.
        """
        with self.assertRaises(ValueError):
            self.kb.load_from_json(self.invalid_json_path)

    def test_load_missing_key_in_rule(self):
        """
        Prueba que se lanza ValueError si a una regla le falta una clave requerida.
        """
        with self.assertRaises(ValueError):
            self.kb.load_from_json(self.missing_key_path)


if __name__ == '__main__':
    unittest.main()