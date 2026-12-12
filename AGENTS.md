# Instrucciones comunes para Codex en ALPHA-PDS

## Contexto y fuentes

ALPHA-PDS es un proyecto académico de Proceso de Desarrollo de Software. El equipo ALPHA prepara un sistema de gestión de un escuadrón operativo. Hito 1 (requisitos y modelado) obtuvo 18,25/20; Hito 2 (metodología e implementación) se entrega el 13 de diciembre de 2026. La Fase 0 solo prepara infraestructura y documentación. Marcos iniciará el dominio cuando el equipo autorice la Fase 1.

- Fuentes de alcance: los 16 RF y el diagrama de casos de uso validado en Hito 1. Consulta [FEATURES](FEATURES.md), las [reglas vinculantes](docs/requisitos/reglas_funcionales.md) y la [matriz](docs/requisitos/matriz_trazabilidad.md). No sustituyas el diagrama validado.
- Consulta el [plan de fases](PLAN.md) para conocer el trabajo autorizado. Si una Issue, un documento y el alcance validado discrepan, no resuelvas la discrepancia inventando una regla: documéntala y solicita validación a Marcos antes de programar.
- Notion es una fuente privada. Consúltala solo si el usuario ha autorizado el acceso y la tarea lo requiere. No modifiques Notion automáticamente, no lo utilices como almacén de código y no copies conversaciones ni enlaces privados al repositorio.

## Arquitectura obligatoria

| Ruta | Responsabilidad | Límite |
| --- | --- | --- |
| `dominio/` | Entidades, invariantes y reglas | No depende de la GUI, la persistencia ni los servicios |
| `aplicacion/` | Coordina los casos de uso | Recibe repositorios por inyección; no crea ni conoce adaptadores concretos |
| `puertos/` | Contratos abstractos de los repositorios | No implementa almacenamiento |
| `adaptadores/gui/` | Adaptador de entrada: interfaz gráfica | Invoca servicios; no contiene reglas de negocio |
| `adaptadores/persistencia/` | Adaptadores de salida: almacenamiento | Implementan contratos; no redefinen reglas de dominio |
| `main.py` (futuro) | Composición e inyección de dependencias | No concentra lógica funcional; no existe en la Fase 0 |

Las pruebas se organizan por capa en `tests/dominio/`, `tests/aplicacion/`, `tests/adaptadores/`, `tests/integracion/` y `tests/infraestructura/`. Mantén en `docs/` la documentación y en `scripts/` solo utilidades autorizadas. Sigue el [diseño técnico](docs/arquitectura/arquitectura_hexagonal.md). No cambies la arquitectura sin aprobación.

## Reglas funcionales vinculantes para fases posteriores

### Aeronaves

- Tienen matrícula, modelo y estado. Estados admitidos: **Disponible**, **No disponible** y **En mantenimiento**.
- Una aeronave retirada no se selecciona para misiones nuevas. Una aeronave No disponible o En mantenimiento no se puede asignar.

### Pilotos

- Tienen nombre, rango e ID. El ID es sensible.
- `Piloto` es la clase base; `Alumno` e `Instructor` son especializaciones. No las sustituyas por un enum de tipo de piloto.
- Los pilotos retirados no se seleccionan para misiones nuevas.

### Misiones

- `Mision` es la base común. `EntrenamientoAutonomo` contiene alumno y aeronave; `EntrenamientoSupervisado` contiene alumno, aeronave e instructor obligatorio. No hay tercera modalidad.
- No implementes Iniciar misión ni añadas estados, fechas, horas o identificadores internos de misión.
- RF-06 modifica exclusivamente las asignaciones, nunca la modalidad. La aeronave de sustitución debe estar registrada y disponible. Valida todos los cambios antes de modificar objetos y no impongas restricciones temporales ni de simultaneidad.
- Conserva RF-12 como «Consultar estado de la misión». No deduzcas de su nombre un ciclo de estados. Valida con Marcos su significado y cómo se selecciona la misión antes de implementarlo.

### Incidencias operativas

- Cada incidencia referencia una aeronave. Estados: **Abierta** o **Cerrada**. Una incidencia abierta se clasifica como **Bloqueante** o **No bloqueante**.
- Si una incidencia abierta es bloqueante, la aeronave queda No disponible. Resolverla no recupera automáticamente la disponibilidad.
- Solo Mantenimiento puede autorizar la recuperación. No se recupera mientras exista alguna incidencia abierta bloqueante. No añadas identificadores internos de incidencia.

### Actores

- **Responsable de Operaciones:** RF-01, RF-02, RF-03, RF-04, RF-05, RF-06, RF-09, RF-10, RF-11, RF-12 y RF-13, incluidas las asignaciones correspondientes durante la creación. No puede ejecutar RF-14.
- **Responsable de Mantenimiento:** RF-09, RF-10, RF-11 y RF-14.
- **Piloto:** RF-12 y RF-13; RF-11 solo a través de Operaciones y con permiso.
- No incorpores autenticación, login, gestión de usuarios, actores nuevos ni prestaciones no aprobadas. Los actores describen responsabilidades, no nuevas cuentas de software.

## Convenciones y comprobaciones

- Python 3.12 como referencia, UTF-8 y cuatro espacios. Módulos, funciones y variables en español con `snake_case`; clases con `PascalCase`; constantes con `MAYUSCULAS_CON_GUIONES_BAJOS`. Los identificadores de código se escriben sin tildes; los comentarios y la documentación, en español de España.
- Mantén interfaces pequeñas, reglas en su capa y nombres relacionados con el vocabulario de requisitos. Evita clases vacías o código provisional. Documenta el motivo de las decisiones que no sean evidentes.
- Usa la biblioteca estándar cuando baste. Mantén herramientas de desarrollo separadas de cualquier futura dependencia de ejecución. No introduzcas un framework gráfico, framework web, autenticación, persistencia real ni base de datos en la Fase 0. La memoria es una propuesta para la Fase 2.
- Utiliza `.venv`; no instales dependencias ni cambies la configuración de Git o del editor globalmente. Ejecuta `python -m ruff check .`, `python -m ruff format --check .` y `python -m pytest` desde la raíz.
- Las pruebas de infraestructura no verifican requisitos funcionales. Cuando se autorice la implementación funcional, prueba reglas, casos límite y rechazos con datos ficticios. Vincula cada caso al RF; no falsees resultados ni ajustes pruebas para ocultar fallos.
- No incluyas ID de pilotos reales, matrículas operativas, credenciales, correos personales, enlaces privados de Notion o documentos institucionales no autorizados. Revisa el diff, los ficheros preparados y las capturas antes de compartirlos.

## Procedimiento por fases

1. Lee este documento y las instrucciones más específicas que existan.
2. Consulta [PLAN](PLAN.md) y [FEATURES](FEATURES.md).
3. Revisa los requisitos afectados, su matriz y los asuntos pendientes de validar.
4. Inspecciona `git status --short --branch` y `git diff` (incluido `--cached` si hay cambios preparados).
5. Identifica los archivos que vas a modificar y comprueba la Issue antes de duplicarla.
6. Conserva los cambios ajenos; no reescribas masivamente, descartes trabajo ni uses operaciones destructivas de Git.
7. Trabaja solo en la tarea y la fase autorizadas. No adelantes fases, cambies requisitos, amplíes alcance ni publiques información privada.
8. Ejecuta las comprobaciones pertinentes; informa explícitamente de las que fallen o no se puedan ejecutar.
9. Actualiza la documentación afectada. Marca casillas en [PLAN](PLAN.md) solo con evidencia; cambia estados en [FEATURES](FEATURES.md) y en la matriz de forma consistente. No marques «Verificado» por haber hecho un commit.
10. Informa de los archivos cambiados, las pruebas ejecutadas y los pasos pendientes. No declares una publicación o verificación que no hayas observado.

Puedes resolver decisiones locales reversibles dentro de la tarea. No cambies la privacidad, invites usuarios, asignes Issues, publiques fuera del destino autorizado ni alteres la arquitectura por iniciativa propia. El flujo de contribuciones está en [CONTRIBUTING](CONTRIBUTING.md).
