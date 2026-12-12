# Reglas funcionales vinculantes

Fuente: alcance confirmado para ALPHA-PDS y diagrama de casos de uso validado en Hito 1. El [registro de requisitos](../../FEATURES.md) conserva los identificadores, las prioridades y las condiciones previstas para cada RF. Estas reglas se documentan, no se implementan en la Fase 0.

| Área | Reglas confirmadas |
| --- | --- |
| Aeronaves | Matrícula, modelo y estado. Estados: Disponible, No disponible y En mantenimiento. Las retiradas no se seleccionan para misiones nuevas. No se asignan aeronaves No disponibles o En mantenimiento. |
| Pilotos | Nombre, rango e ID (sensible). `Piloto` es la base; `Alumno` e `Instructor` son especializaciones, no valores de un enum. Los pilotos retirados no se seleccionan para misiones nuevas. |
| Misiones | `Mision` es la base. `EntrenamientoAutonomo`: alumno y aeronave. `EntrenamientoSupervisado`: alumno, aeronave e instructor obligatorio. No hay tercera modalidad. No se añade Iniciar misión, estados, fechas, horas ni identificadores internos. |
| Cambio de misión | RF-06 solo modifica las asignaciones. No se puede cambiar de modalidad. La aeronave de sustitución debe estar registrada y disponible. Valida todos los cambios antes de modificar los objetos. No se añaden restricciones temporales o de simultaneidad. RF-12 conserva su formulación sin inventar estados. |
| Incidencias | Cada incidencia referencia una aeronave. Estados: Abierta o Cerrada. Una abierta es Bloqueante o No bloqueante. Una abierta bloqueante implica aeronave No disponible. Resolver una incidencia no recupera automáticamente la disponibilidad. No se añade identificador interno de incidencia. |
| Disponibilidad | Solo Mantenimiento puede autorizar la recuperación. No puede recuperarse mientras haya alguna incidencia abierta bloqueante. Operaciones no puede ejecutar RF-14. |

## Actores y alcance

- **Responsable de Operaciones:** RF-01, RF-02, RF-03, RF-04, RF-05, RF-06, RF-09, RF-10, RF-11, RF-12 y RF-13; incluye las asignaciones correspondientes al crear la misión.
- **Responsable de Mantenimiento:** RF-09, RF-10, RF-11 y RF-14.
- **Piloto:** RF-12 y RF-13. RF-11 solo a través del Responsable de Operaciones y con permiso.

No forman parte del alcance la autenticación, el inicio de sesión, la gestión de usuarios ni otros actores. RF-15 y RF-16 corresponden a modalidades de RF-05, con prioridad alta propuesta; no se deducen casos independientes ni nuevos actores.

## Decisiones funcionales pendientes

Anota la duda en el RF y la Issue correspondientes y solicita validación a Marcos antes de programarla. En particular, no se conoce el significado operativo de RF-12 ni cómo seleccionar la misión sin inventar identificadores o estados. También se deben confirmar el tratamiento del historial tras la retirada, los campos editables de incidencia y la información visible en las consultas. No son prestaciones nuevas ni excusas para modificar el diagrama validado.
