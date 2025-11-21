# Especificación Funcional del Sistema

## 1. Introducción

Este documento define los requisitos funcionales y no funcionales del Sistema Experto Médico con Inferencia Lógica y Gestión de Procesos. Su objetivo es describir en detalle las capacidades del sistema y el comportamiento esperado desde la perspectiva del usuario.

## 2. Alcance del Sistema

El sistema está diseñado como una herramienta educativa y de apoyo para el diagnóstico preliminar de enfermedades comunes. No pretende reemplazar el juicio de un profesional médico, sino demostrar la integración de conceptos de Inteligencia Artificial y Sistemas Operativos.

## 3. Requisitos Funcionales (RF)

Los requisitos funcionales describen las operaciones y funcionalidades que el sistema debe ser capaz de realizar.

### RF-01: Registro de Pacientes

*   **Descripción:** El sistema debe permitir al usuario registrar un nuevo paciente proporcionando su nombre y seleccionando sus síntomas de una lista predefinida.
*   **Criterios de Aceptación:**
    *   Debe existir un campo de texto para ingresar el nombre del paciente.
    *   Debe mostrarse una lista de todos los síntomas conocidos por el sistema mediante casillas de verificación (checkboxes).
    *   Debe haber un botón para enviar el formulario y agregar al paciente.
    *   El sistema debe validar que se haya ingresado un nombre y se haya seleccionado al menos un síntoma antes de aceptar el registro.

### RF-02: Gestión de la Cola de Atención

*   **Descripción:** El sistema debe gestionar una cola de pacientes registrados que esperan ser diagnosticados, utilizando una política de planificación FIFO (First-In, First-Out).
*   **Criterios de Aceptación:**
    *   Los pacientes recién registrados deben ser añadidos al final de la cola de espera.
    *   El sistema debe procesar a los pacientes en el orden en que fueron agregados.
    *   La interfaz debe mostrar visualmente la lista de pacientes en la cola.

### RF-03: Simulación del Ciclo de Vida del Proceso

*   **Descripción:** El sistema debe simular el ciclo de vida de un paciente como si fuera un proceso en un sistema operativo, pasando por diferentes estados.
*   **Criterios de Aceptación:**
    *   Un paciente recién registrado debe estar en estado **"En Espera"**.
    *   Cuando el sistema comienza a diagnosticar a un paciente, su estado debe cambiar a **"Ejecutando"**.
    *   Una vez que se completa el diagnóstico, el estado del paciente debe cambiar a **"Terminado"**.
    *   La interfaz debe representar visualmente cada estado de forma clara (por ejemplo, con colores o etiquetas de texto).

### RF-04: Diagnóstico Automático por Inferencia

*   **Descripción:** El sistema debe ser capaz de inferir un diagnóstico y una recomendación a partir de los síntomas de un paciente en estado "Ejecutando".
*   **Criterios de Aceptación:**
    *   El sistema debe utilizar un motor de inferencia basado en reglas de encadenamiento hacia adelante.
    *   La base de conocimientos (reglas) debe ser cargada desde un archivo externo (`reglas_medicas.json`).
    *   Si los síntomas coinciden con una regla, se debe devolver la conclusión y recomendación de esa regla.
    *   Si no hay coincidencias, se debe devolver un resultado por defecto indicando que no se pudo determinar el diagnóstico.

### RF-05: Visualización de Resultados

*   **Descripción:** Una vez que un paciente llega al estado "Terminado", los resultados de su diagnóstico deben mostrarse en la interfaz.
*   **Criterios de Aceptación:**
    *   La tarjeta del paciente en la cola de atención debe mostrar el diagnóstico y la recomendación obtenidos.
    *   Los resultados deben permanecer visibles para que el usuario pueda consultarlos.

## 4. Requisitos No Funcionales (RNF)

Los requisitos no funcionales describen las características de calidad y las restricciones del sistema.

*   **RNF-01 (Usabilidad):** La interfaz gráfica debe ser intuitiva, limpia y fácil de usar, requiriendo una mínima curva de aprendizaje.
*   **RNF-02 (Rendimiento):** La interfaz de usuario debe permanecer responsiva en todo momento. Las operaciones de diagnóstico, aunque simuladas con un retraso, no deben bloquear la interacción del usuario.
*   **RNF-03 (Modularidad):** La arquitectura del sistema debe ser modular, permitiendo que se puedan añadir nuevas reglas médicas o incluso nuevos algoritmos de planificación sin necesidad de modificar componentes centrales.
*   **RNF-04 (Transparencia):** El razonamiento del sistema debe ser transparente. Al estar basado en reglas explícitas, debe ser posible rastrear por qué se llegó a un diagnóstico específico.
*   **RNF-05 (Portabilidad):** La aplicación debe poder ejecutarse en diferentes sistemas operativos (Windows, macOS, Linux) que tengan Python instalado.