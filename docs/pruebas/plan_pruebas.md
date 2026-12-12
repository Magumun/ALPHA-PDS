# Plan de pruebas

## Fase 0: verificaciones de infraestructura

Las pruebas Pytest importan los paquetes del proyecto, comprueban los archivos fundamentales, contrastan la configuración de Python con CI, validan los YAML de las plantillas y comprueban la secuencia RF-01 a RF-16 en el registro y la matriz. No ejecutan una aplicación ni cubren requisitos funcionales.

Ejecuta `python -m ruff check .`, `python -m ruff format --check .` y `python -m pytest` con `.venv`. Los resultados que se hayan observado figuran en las [evidencias del repositorio](../repositorio/07_evidencias.md).

## Fases posteriores: pruebas funcionales previstas

| Nivel | Qué se verificará cuando exista implementación |
| --- | --- |
| Dominio | Atributos, especializaciones, estados permitidos de aeronaves e incidencias e invariantes de las asignaciones. |
| Aplicación | Coordinación con repositorios inyectados, validación de todos los cambios antes de modificar objetos y reglas de los actores. |
| Adaptadores | Cumplimiento de los contratos de repositorio y conexión de la interfaz con los servicios sin duplicar reglas. |
| Integración | Recorridos entre capas de acuerdo con el alcance aprobado, usando datos y almacenamiento de prueba. |

La [matriz de trazabilidad](../requisitos/matriz_trazabilidad.md) define CP-01 a CP-16. Prioriza casos de rechazo de aeronaves no disponibles o retiradas, instructor ausente, modificación inválida sin efectos parciales y recuperación de disponibilidad impedida por un bloqueo abierto. Para CP-12 no se diseña un resultado hasta que se aclare qué significa la consulta en el alcance aprobado. No se introducen restricciones nuevas solo para facilitar pruebas.

Cuando se ejecuten, registra identificador del caso, RF, commit o PR, entorno, resultado y evidencia revisable. Usa datos completamente ficticios. Un caso no ejecutado no equivale a un fallo ni a un éxito. Solo cambia el estado a Verificado si se ejecutaron los casos exigidos y se puede consultar el resultado.
