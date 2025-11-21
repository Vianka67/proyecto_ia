import pathlib
import json

# --- Rutas del Proyecto ---

# Ruta raíz del proyecto. `pathlib.Path(__file__)` es la ruta a este archivo (config.py).
# `.parent` sube un nivel (a 'src'). `.parent.parent` sube dos niveles, llegando a la raíz.
PROJECT_ROOT = pathlib.Path(__file__).parent.resolve().parent

# Ruta a la carpeta de datos
DATA_PATH = PROJECT_ROOT / "data"

# Ruta específica al archivo de reglas médicas
RULES_FILE_PATH = DATA_PATH / "reglas_medicas.json"

# Ruta específica al archivo de pacientes de ejemplo
EXAMPLE_PATIENTS_FILE_PATH = DATA_PATH / "ejemplos_pacientes.json"


# --- Configuración del Sistema Experto ---

def _load_all_symptoms_from_rules(file_path: pathlib.Path) -> list[str]:
    """
    Carga dinámicamente todos los síntomas únicos desde el archivo de reglas JSON.
    Esto evita tener que mantener la lista de síntomas manualmente.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            rules_data = json.load(f)
        
        symptoms_set = set()
        for rule in rules_data:
            if 'conditions' in rule and isinstance(rule['conditions'], list):
                symptoms_set.update(rule['conditions'])
        
        return sorted(list(symptoms_set))
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"ADVERTENCIA: No se pudo cargar la lista de síntomas desde '{file_path}'. Error: {e}")
        # Devolver una lista vacía como fallback para que la app no falle al iniciar.
        return []

# Cargar dinámicamente todos los síntomas desde la base de conocimientos.
ALL_SYMPTOMS = _load_all_symptoms_from_rules(RULES_FILE_PATH)

# --- Configuración de Prioridades ---
# Síntomas que se consideran críticos y que darán mayor prioridad a un paciente.
CRITICAL_SYMPTOMS = {
    "dificultad para respirar",
    "dolor en el pecho que empeora al acostarse",
    "dolor en el pecho", # Añadimos un síntoma más general
    "desmayo",
    "piel amarillenta",
    "confusión" # Otro ejemplo de síntoma crítico
}

# --- Configuración de la Simulación ---

# Tiempo (en milisegundos) que simula la "atención" de un paciente.
DIAGNOSIS_DELAY_MS = 2000