# Hito 2: documentación del proyecto ALPHA-PDS

## Revisión de requisitos

El catálogo del Hito 1 sirvió de base para los 16 requisitos funcionales del Hito 2, que abarcan aeronaves, pilotos, misiones de entrenamiento e incidencias operativas. La [matriz de trazabilidad](../requisitos/matriz_trazabilidad.md) conserva los identificadores y vincula la implementación de cada requisito con su Issue, un caso de aceptación y pruebas existentes. Los casos de aceptación no se han verificado por separado en su totalidad.

## Revisión de diagramas

El [diagrama de casos de uso del Hito 2](../diagramas/README.md) actualiza el del Hito 1. La versión incorporada al repositorio incluye los tres actores y los 16 requisitos. Se conserva en formato editable PlantUML y en SVG para su consulta. El [esquema de arquitectura](../arquitectura/arquitectura_hexagonal.md) explica cómo se distribuyen las responsabilidades en el código integrado.

## Repositorio y evidencias

El repositorio [ALPHA-PDS](https://github.com/Magumun/ALPHA-PDS) utiliza `main` como rama de integración. El 13 de diciembre de 2026, el enlace se pudo consultar sin iniciar sesión. SIGEA se incorporó mediante la [Pull Request #17](https://github.com/Magumun/ALPHA-PDS/pull/17), y la [integración continua en `main`](https://github.com/Magumun/ALPHA-PDS/actions/runs/49116834563) se completó correctamente. El [hito de GitHub](https://github.com/Magumun/ALPHA-PDS/milestone/1) reúne las 16 tareas de requisitos, que siguen abiertas.

## Metodología y reparto de tareas

El equipo ha organizado el trabajo en incrementos pequeños. Cada requisito tiene una tarea en GitHub con sus criterios de aceptación y una prueba prevista. Para seguir el avance se propone un flujo Kanban con cuatro estados: Pendiente, En curso, En revisión y Completada. En esta fase está configurado el seguimiento mediante Issues y un hito, pero no se ha podido verificar el tablero en GitHub Projects.

Manuel se ha encargado de crear y configurar el repositorio, preparar el entorno de desarrollo y verificar la integración continua. Marcos ha contribuido al diseño técnico y ha incorporado la implementación de SIGEA. El reparto inicial reservaba a Pablo y Miguel Ángel tareas de documentación e informes, sin excluir su participación en la programación. La atribución definitiva de esas aportaciones se recogerá según el trabajo que el equipo pueda acreditar.

La implementación se preparó en una rama temporal y se incorporó a la rama principal mediante una Pull Request. Antes de integrar futuros cambios se comprobarán su alcance, la documentación afectada y el resultado de las pruebas automáticas.

## Proceso de desarrollo y arquitectura

La primera fase preparó un entorno reproducible con Python 3.12 como referencia. Después se desarrollaron el dominio, los contratos de repositorio, los adaptadores en memoria, los servicios y la interfaz gráfica. La separación permite comprobar las reglas del sistema sin abrir la aplicación ni depender de una base de datos.

SIGEA utiliza una arquitectura hexagonal. El dominio contiene las entidades y sus reglas. Los servicios de aplicación coordinan los casos de uso, comprueban los permisos y reciben los repositorios a través de contratos. La interfaz PySide6 llama a los servicios sin acceder directamente a los repositorios. El punto de entrada conecta los componentes. Los registros se mantienen en memoria al cambiar de perfil y se pierden al cerrar la aplicación. La selección de perfil no requiere iniciar sesión.

Se generó un ejecutable para Windows con PyInstaller. En la revisión del código integrado, Codex ejecutó 63 pruebas de SIGEA y las 12 de infraestructura, y Ruff no detectó incidencias. También pasó la comprobación continua de GitHub. Quedan por acreditar los criterios de aceptación no cubiertos y comprobar el ejecutable en un Windows sin Python instalado.
