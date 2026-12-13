# Configuración del repositorio: aportación de Manuel

Este informe recoge la configuración inicial del 12/12/2026, no el estado final de SIGEA. Para la revisión posterior a su integración, consulta la [lista de entrega](../entregas/checklist_hito2.md).

## Objetivo y situación inicial

La aportación de Manuel en esta fase consiste en preparar el espacio técnico en el que colaborarán los cuatro integrantes: control de versiones, herramientas de desarrollo, comprobaciones y documentación. La carpeta local no tenía historial de ALPHA-PDS. Git detectaba un repositorio superior ajeno; por ello se inicializó aquí un repositorio independiente, sin incorporar su historial ni modificar sus cambios. Un registro local preexistente se conserva y no se versiona.

## Elección de GitHub y privacidad

Git y GitHub separan dos responsabilidades: Git registra el historial local; GitHub aloja una copia compartida con ramas, Pull Requests, Issues e integración continua. Esta combinación facilita explicar qué se cambió, cuándo y con qué comprobaciones. Se verificó la cuenta propietaria antes de crear [ALPHA-PDS](https://github.com/Magumun/ALPHA-PDS) como repositorio privado con rama principal `main`.

No se añadió una licencia ni se publicaron documentos originales de la asignatura. Las invitaciones quedan fuera de esta configuración automática: Manuel debe confirmar los nombres exactos de las cuentas de Marcos, Pablo y Miguel Ángel antes de enviarlas. En un repositorio personal privado, los colaboradores invitados pueden escribir e integrar cambios. No se impone una aprobación obligatoria ni se designa a Manuel como revisor imprescindible.

## Organización y entorno

El código futuro se separa en dominio, aplicación, puertos y adaptadores porque las reglas no deben depender de una interfaz o un sistema de almacenamiento. Para mantener esa separación desde el inicio se versionan los paquetes básicos y se reservan directorios para las pruebas de cada capa. Todavía no existen entidades, servicios, interfaz, persistencia real ni un punto de entrada.

Se usa Python 3.12 como referencia. El entorno `.venv` aísla las herramientas; los scripts de preparación para PowerShell y Bash comprueban Python y resuelven las dependencias de desarrollo sin instalaciones globales. Las versiones directas están fijadas en [requirements-dev.txt](../../requirements-dev.txt), y [pyproject.toml](../../pyproject.toml) centraliza el comportamiento de Ruff y Pytest. Las recomendaciones compartidas de VS Code ayudan a elegir intérprete y formato sin escribir configuraciones personales. Git y EditorConfig establecen finales de línea y convenciones coherentes para reducir cambios de formato accidentales.

## Trabajo del equipo y control de calidad

Las ramas temporales permiten desarrollar cambios pequeños sin alterar directamente `main`. Los mensajes de commit identifican el propósito del cambio; la plantilla de PR recoge motivos, resultados y límites. Las plantillas de Issues recogen el alcance y la evidencia esperada. GitHub Actions ejecuta análisis con Ruff, comprobación de formato y Pytest con Python 3.12; su utilidad en esta fase es detectar incoherencias del entorno, no demostrar requisitos funcionales.

El registro [FEATURES](../../FEATURES.md) y la [matriz](../requisitos/matriz_trazabilidad.md) conservan los RF-01 a RF-16. Cada requisito se asocia a un caso de prueba previsto y a su tarea técnica. Este registro permite saber qué falta sin inventar resultados. El modelo no añade cuentas de usuario, inicio de sesión ni autenticación.

## Uso responsable de IA, beneficios y límites

Codex ayuda a preparar y revisar archivos y comprobaciones. El equipo conserva la responsabilidad sobre qué incorpora al historial, qué atribuye a cada persona y qué presenta al profesor. Las [instrucciones del proyecto](../../AGENTS.md) obligan a preservar el alcance, el trabajo ajeno y la confidencialidad. Notion se mantiene como fuente privada, no como almacén de código.

La base común reduce diferencias de herramientas, facilita el primer cambio de cada integrante y deja evidencias de las decisiones técnicas. El almacenamiento en memoria es una propuesta para la primera iteración funcional, no una solución probada. Siguen pendientes la incorporación de colaboradores, la comprobación del tablero, el inicio autorizado del dominio y la aportación del diagrama validado por el canal académico correspondiente. El [registro de evidencias](07_evidencias.md) distingue qué se configuró y qué se observó en GitHub y en los ensayos locales.
