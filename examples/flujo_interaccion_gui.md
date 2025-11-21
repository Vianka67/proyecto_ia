# Flujo de Interacción con la Interfaz Gráfica (GUI)

Este documento describe el paso a paso de la interacción de un usuario con el Sistema Experto Médico, desde el registro de un paciente hasta la visualización de su diagnóstico.

## 1. Estado Inicial de la Aplicación

Al ejecutar la aplicación, el usuario es recibido con la ventana principal, la cual está dividida en dos secciones:

*   **Izquierda (Formulario de Registro):** Contiene los campos para ingresar el nombre de un nuevo paciente y seleccionar sus síntomas.
*   **Derecha (Cola de Atención):** Muestra un mensaje indicando que "No hay pacientes en el sistema".

<!-- ![Estado Inicial](ruta/a/imagen_estado_inicial.png) -->

## 2. Registro de un Nuevo Paciente

El usuario realiza las siguientes acciones en el panel izquierdo:

1.  **Ingresa el nombre del paciente** en el campo de texto "Nombre del Paciente".
2.  **Selecciona uno o más síntomas** de la lista desplazable, marcando las casillas correspondientes.
3.  **Hace clic en el botón "Agregar Paciente a la Cola"**.

<!-- ![Registro de Paciente](ruta/a/imagen_registro.png) -->

## 3. Confirmación y Actualización de la UI

Inmediatamente después de hacer clic en el botón:

1.  Aparece una ventana emergente con un mensaje de éxito, por ejemplo: `"Paciente 'Juan Pérez' agregado a la cola de atención."`.
2.  El formulario de registro se limpia automáticamente, quedando listo para un nuevo ingreso.
3.  El nuevo paciente aparece en la sección "Cola de Atención" con el estado **"En Espera"** y un borde de color gris.

<!-- !Paciente en Cola -->

## 4. Simulación del Proceso de Diagnóstico

El sistema procesa la cola de manera automática siguiendo la política FIFO:

1.  **Inicio del Diagnóstico:** Si no hay otro paciente siendo atendido, el primer paciente en la cola cambia su estado a **"Ejecutando..."**. El borde de su tarjeta se vuelve azul para indicar que está siendo procesado activamente.

    <!-- !Paciente Ejecutando -->

2.  **Finalización del Diagnóstico:** Después de un breve retraso simulado (para representar el tiempo de consulta), el proceso finaliza:
    *   El estado del paciente cambia a **"Terminado"**.
    *   El borde de su tarjeta se vuelve verde.
    *   Debajo del nombre y estado, aparecen los resultados: el **Diagnóstico** y la **Recomendación** generados por el motor de inferencia.

    <!-- !Paciente Terminado -->

## 5. Procesamiento Secuencial

*   Si había más pacientes en la cola de espera, el sistema automáticamente toma al siguiente, lo pasa al estado "Ejecutando..." y repite el ciclo de diagnóstico.
*   Los pacientes terminados permanecen en la lista, mostrando su resultado final para consulta.