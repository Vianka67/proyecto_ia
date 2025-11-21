# Sistema Experto Médico con Inferencia Lógica y Gestión de Procesos

Este proyecto integra conceptos de Inteligencia Artificial simbólica y Sistemas Operativos en el desarrollo de un Sistema Experto para el diagnóstico preliminar de enfermedades comunes, simulando al mismo tiempo la gestión de pacientes como procesos dentro de un entorno computacional.

![Captura de pantalla de la aplicación](assets/images/screenshot.png) <!-- Reemplazar con una captura de pantalla real -->

## 🌟 Características Principales

*   **Sistema Experto Basado en Reglas:** Utiliza una base de conocimientos con reglas lógicas del tipo “SI... ENTONCES” para relacionar síntomas con posibles diagnósticos.
*   **Motor de Inferencia:** Implementa un enfoque de **encadenamiento hacia adelante** para deducir conclusiones a partir de los síntomas proporcionados.
*   **Simulación de Sistema Operativo:** Modela a cada paciente como un proceso con estados definidos (`EN ESPERA`, `EJECUTANDO`, `TERMINADO`), gestionando su ciclo de vida.
*   **Planificador FIFO:** Organiza el flujo de atención de los pacientes utilizando una política de planificación **First-In, First-Out**, asegurando un trato justo y ordenado.
*   **Interfaz Gráfica Moderna:** Desarrollada con `customtkinter` para ofrecer una experiencia de usuario limpia, atractiva y responsiva.
*   **Arquitectura Modular:** El código está claramente separado en capas (núcleo de IA, gestión de procesos, interfaz de usuario), lo que facilita su mantenimiento y escalabilidad.

## 📂 Estructura del Proyecto

El proyecto está organizado en las siguientes carpetas principales:

```
└── 📁proyecto-ia-os
    ├── 📁data          # Contiene los archivos JSON con las reglas médicas.
    ├── 📁src           # Código fuente principal de la aplicación.
    │   ├── 📁core      # Lógica del sistema experto (reglas, base de conocimiento, motor de inferencia).
    │   ├── 📁processes # Simulación de procesos y planificador FIFO.
    │   └── 📁ui        # Componentes de la interfaz gráfica (vistas, controladores, widgets).
    └── 📁tests         # Pruebas unitarias para garantizar la fiabilidad del sistema.
```

## 🚀 Puesta en Marcha

Sigue estos pasos para configurar y ejecutar el proyecto en tu entorno local.

### Prerrequisitos

*   Python 3.10 o superior.

### 1. Clonar el Repositorio

```bash
git clone https://github.com/tu-usuario/proyecto-ia-os.git
cd proyecto-ia-os
```

### 2. Crear un Entorno Virtual

Es una buena práctica trabajar dentro de un entorno virtual para aislar las dependencias del proyecto.

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

El archivo `requirements.txt` contiene la única dependencia necesaria para la interfaz gráfica.

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la Aplicación

Una vez instaladas las dependencias, puedes iniciar la aplicación ejecutando el script principal.

```bash
python src/main.py
```

Se abrirá la ventana del sistema, donde podrás comenzar a registrar pacientes y observar la simulación en tiempo real.

## 🧪 Ejecución de Pruebas

El proyecto incluye un conjunto de pruebas unitarias para validar el correcto funcionamiento del motor de inferencia, la base de conocimientos y el planificador.

Para ejecutar todas las pruebas, utiliza el siguiente comando desde la raíz del proyecto:

```bash
python -m unittest discover tests
```

Si deseas ejecutar un archivo de prueba específico:

```bash
# Ejemplo para probar el motor de inferencia
python -m unittest tests/test_inference_engine.py
```

## 🛠️ Tecnologías Utilizadas

*   **Lenguaje:** Python 3.12
*   **Interfaz Gráfica:** CustomTkinter
*   **Pruebas:** Unittest

## 🤝 Contribuciones

Este proyecto tiene un propósito principalmente educativo. Las contribuciones que busquen mejorar la claridad del código, añadir más ejemplos didácticos o proponer nuevas funcionalidades (como otros algoritmos de planificación) son bienvenidas.