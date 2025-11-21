# Diseño de la Arquitectura del Sistema

Este documento detalla la arquitectura de software del Sistema Experto Médico, diseñada para ser modular, escalable y fácil de mantener. La arquitectura se divide en tres capas principales que separan la lógica del negocio, la simulación de procesos y la interfaz de usuario.

## 1. Arquitectura en Capas

El sistema sigue un patrón de arquitectura en capas, lo que permite un bajo acoplamiento entre los componentes.

1.  **Capa de Lógica (Core - IA):** El cerebro del sistema. Es responsable del razonamiento y la toma de decisiones.
2.  **Capa de Simulación (Processes - SO):** Gestiona el flujo de pacientes, tratándolos como procesos de un sistema operativo.
3.  **Capa de Presentación (UI):** Proporciona la interfaz gráfica para la interacción con el usuario. Sigue un patrón similar a MVC (Modelo-Vista-Controlador).

### Diagrama de Arquitectura

```mermaid
graph TD
    subgraph "Capa de Presentación (UI)"
        direction LR
        subgraph "Vistas"
            PV(PatientFormView)
            QV(QueueView)
        end
        subgraph "Controladores"
            PC(PatientController)
            MC(MainController)
        end
    end

    subgraph "Capa de Lógica (Core)"
        direction LR
        IE(InferenceEngine)
        KB(KnowledgeBase)
        R(Rule)
    end

    subgraph "Capa de Simulación (Processes)"
        direction LR
        S(SchedulerFIFO)
        P(MedicalProcess)
    end

    PV -- 1. add_patient() --> PC
    PC -- 2. add_patient() --> MC
    MC -- 3. Crea --> P
    MC -- 4. add_process() --> S
    MC -- 5. run_next_process() --> S
    S -- 6. Devuelve Proceso --> MC
    MC -- 7. diagnose() --> IE
    IE -- 8. Itera sobre --> KB
    KB -- Contiene --> R
    IE -- 9. Devuelve Diagnóstico --> MC
    MC -- 10. set_diagnosis() --> P
    MC -- 11. finish_current_process() --> S
    MC -- 12. update_queue_display() --> QV
```

## 2. Descripción de Componentes por Capa

### 2.1. Capa de Lógica (Core)

*   **`Rule`**: Representa una única regla de inferencia (`SI {condiciones} ENTONCES {conclusión}`). Es la unidad atómica de conocimiento.
*   **`KnowledgeBase`**: Actúa como un contenedor para todas las `Rule`s. Es responsable de cargar y gestionar el conocimiento desde una fuente externa (ej. `reglas_medicas.json`).
*   **`InferenceEngine`**: Implementa el algoritmo de razonamiento (encadenamiento hacia adelante). Recibe un conjunto de hechos (síntomas) y utiliza la `KnowledgeBase` para encontrar una conclusión válida.

### 2.2. Capa de Simulación de Procesos (Processes)

*   **`MedicalProcess`**: Modela a un paciente como un proceso computacional. Contiene su ID, nombre, síntomas, estado (`EN_ESPERA`, `EJECUTANDO`, `TERMINADO`) y el resultado del diagnóstico.
*   **`SchedulerFIFO`**: Implementa la política de planificación "First-In, First-Out". Gestiona una cola de `MedicalProcess` y decide cuál es el siguiente en ser atendido, controlando el flujo de la simulación.

### 2.3. Capa de Presentación (UI)

Esta capa se organiza siguiendo un patrón similar a MVC para separar la lógica de la visualización.

*   **Vistas (`/views`)**:
    *   `AppWindow`: La ventana principal de la aplicación.
    *   `MainView`: El contenedor que organiza las vistas secundarias en un layout de rejilla.
    *   `PatientFormView`: El formulario donde el usuario introduce el nombre y selecciona los síntomas. No contiene lógica de negocio.
    *   `QueueView`: El panel que visualiza la lista de pacientes, sus estados y diagnósticos. Se actualiza dinámicamente.

*   **Controladores (`/controllers`)**:
    *   `PatientController`: Valida las entradas del `PatientFormView` (ej. que el nombre no esté vacío) y comunica las acciones al `MainController`.
    *   `MainController`: Es el orquestador principal. Recibe las peticiones, interactúa con las capas de Lógica y Simulación, y ordena a las vistas que se actualicen.

*   **Widgets (`/widgets`)**:
    *   `PatientListWidget`: Un componente de UI reutilizable que encapsula la lógica para mostrar la información de un único paciente, incluyendo su estado y diagnóstico.

## 3. Flujo de Datos y Control

El flujo principal de la aplicación se desencadena con la acción del usuario:

1.  **Entrada del Usuario:** El usuario llena el `PatientFormView` y hace clic en "Agregar Paciente".
2.  **Validación:** La vista llama al `PatientController`, que valida los datos.
3.  **Orquestación:** Si los datos son válidos, el `PatientController` invoca al `MainController`.
4.  **Creación del Proceso:** El `MainController` crea una instancia de `MedicalProcess` con los datos del paciente y la añade al `SchedulerFIFO`.
5.  **Inicio de Simulación:** El `MainController` le pide al `SchedulerFIFO` que ejecute el siguiente proceso.
6.  **Diagnóstico:** Cuando un proceso se está "ejecutando", el `MainController` pasa los síntomas del paciente al `InferenceEngine`.
7.  **Obtención de Resultados:** El `InferenceEngine` devuelve un diagnóstico y una recomendación.
8.  **Finalización:** El `MainController` actualiza el objeto `MedicalProcess` con el resultado, notifica al `SchedulerFIFO` que el proceso ha terminado y libera el "espacio de atención".
9.  **Actualización de la UI:** Finalmente, el `MainController` le pide a la `QueueView` que se redibuje para reflejar todos los cambios de estado y los nuevos resultados.
10. **Ciclo:** El `MainController` intenta procesar al siguiente paciente en la cola, repitiendo el ciclo desde el paso 5.