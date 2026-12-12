# Registro de requisitos funcionales

Fuente: alcance confirmado para ALPHA-PDS, a partir de los requisitos y el diagrama de casos de uso validados en Hito 1. Los nombres, los identificadores y las prioridades se mantienen sin cambios. Los módulos son propuestas, no archivos implementados.

**Estados:** Pendiente → En desarrollo → En revisión → Implementado → Verificado. «Implementado» indica que el cambio existe e integra las capas que correspondan; «Verificado» exige una prueba funcional ejecutada y una evidencia vinculada. La prueba de infraestructura no cambia el estado de ningún RF. Las dependencias y los casos previstos orientan el desarrollo, no sustituyen los criterios validados.

- [Reglas funcionales vinculantes](docs/requisitos/reglas_funcionales.md)
- [Matriz de trazabilidad](docs/requisitos/matriz_trazabilidad.md)
- [Plan de pruebas](docs/pruebas/plan_pruebas.md)

## RF-01

- **Nombre:** Registrar aeronave
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones

Incorporar una aeronave al registro del escuadrón con su matrícula, modelo y estado.

- **Dependencias:** Ninguna funcional previa confirmada.
- **Módulos previstos:** `dominio/aeronave.py`, `aplicacion/aeronaves.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-01: registrar una aeronave con estado admitido y rechazar un estado ajeno al catálogo.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- La aeronave queda registrada con matrícula, modelo y uno de los estados permitidos: Disponible, No disponible o En mantenimiento.

## RF-02

- **Nombre:** Eliminar aeronave
- **Prioridad:** Media
- **Actor:** Responsable de Operaciones

Retirar una aeronave del registro operativo para que no se seleccione en misiones nuevas.

- **Dependencias:** RF-01 para disponer de una aeronave registrada.
- **Módulos previstos:** `dominio/aeronave.py`, `aplicacion/aeronaves.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-02: retirar una aeronave y comprobar que no se admite en una misión nueva.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- La aeronave retirada no puede seleccionarse en nuevas misiones.
- El tratamiento del historial y la forma de retirada (lógica o física) quedan pendientes de concretar.

## RF-03

- **Nombre:** Registrar piloto
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones

Incorporar un piloto al registro con nombre, rango e ID, tratado como dato sensible.

- **Dependencias:** Ninguna funcional previa confirmada.
- **Módulos previstos:** `dominio/piloto.py`, `aplicacion/pilotos.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-03: registrar pilotos ficticios como Alumno e Instructor y verificar los atributos previstos.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- El registro conserva nombre, rango e ID.
- El modelo utiliza Piloto como base y Alumno e Instructor como especializaciones; no utiliza un enum para sustituirlas.

## RF-04

- **Nombre:** Eliminar piloto
- **Prioridad:** Media
- **Actor:** Responsable de Operaciones

Retirar un piloto del registro operativo para que no vuelva a seleccionarse en misiones nuevas.

- **Dependencias:** RF-03 para disponer de un piloto registrado.
- **Módulos previstos:** `dominio/piloto.py`, `aplicacion/pilotos.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-04: retirar un piloto y comprobar que una misión nueva no permite seleccionarlo.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Un alumno o instructor retirado no se puede seleccionar en una misión nueva.
- El tratamiento del historial y la forma de retirada quedan pendientes de concretar.

## RF-05

- **Nombre:** Crear misión
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones

Crear una misión de entrenamiento autónomo o supervisado con las asignaciones de la modalidad elegida.

- **Dependencias:** RF-01, RF-03, RF-07 y la modalidad RF-15 o RF-16; RF-08 cuando se requiera instructor.
- **Módulos previstos:** `dominio/mision.py`, `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-05: crear una misión válida de cada modalidad y rechazar una supervisada sin instructor.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Se admite únicamente entrenamiento autónomo o supervisado.
- Ambas modalidades requieren alumno y aeronave; la supervisada exige además instructor.
- No se añaden fecha, hora, estado, identificador interno ni operación de inicio.

## RF-06

- **Nombre:** Modificar misión
- **Prioridad:** Media
- **Actor:** Responsable de Operaciones

Modificar exclusivamente las asignaciones de una misión sin cambiar su modalidad.

- **Dependencias:** RF-05, RF-07 y, para la supervisada, RF-08.
- **Módulos previstos:** `dominio/mision.py`, `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-06: probar un cambio válido y otro con aeronave no disponible, verificando que el segundo no altera la misión.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Solo se modifican las asignaciones; no se cambia la modalidad.
- La aeronave de sustitución está registrada y disponible; la supervisada mantiene un instructor.
- Si una validación falla, ninguna asignación se modifica. No se imponen restricciones temporales o de simultaneidad.

## RF-07

- **Nombre:** Asignar alumno y aeronave
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones (como parte de la creación de la misión)

Asignar un alumno y una aeronave en las dos modalidades previstas, sin definir un flujo independiente.

- **Dependencias:** RF-01 y RF-03; forma parte de RF-05 y se conserva la regla correspondiente al editar asignaciones en RF-06.
- **Módulos previstos:** `dominio/mision.py`, `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-07: validar una asignación y rechazar un alumno retirado y cada condición de aeronave no seleccionable.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- La asignación incluye un alumno y una aeronave disponible.
- No se pueden elegir alumnos retirados ni aeronaves retiradas, no disponibles o en mantenimiento para una misión nueva.

## RF-08

- **Nombre:** Asignar instructor
- **Prioridad:** Media
- **Actor:** Responsable de Operaciones (como parte de la creación de la misión)

Asignar el instructor obligatorio al entrenamiento supervisado; el autónomo no incluye instructor.

- **Dependencias:** RF-03 y RF-16 como parte de RF-05; RF-06 para el cambio de asignación.
- **Módulos previstos:** `dominio/mision.py`, `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-08: probar instructor válido, ausencia de instructor e instructor retirado en la modalidad supervisada.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- En la modalidad supervisada se exige un Instructor y no se selecciona uno retirado para una misión nueva.
- La modalidad autónoma no admite instructor como parte de su composición.

## RF-09

- **Nombre:** Introducir incidencia operativa
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones y Responsable de Mantenimiento

Registrar una incidencia operativa referida a una aeronave.

- **Dependencias:** RF-01 para disponer de la aeronave referenciada.
- **Módulos previstos:** `dominio/incidencia.py`, `aplicacion/incidencias.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-09: introducir una incidencia abierta bloqueante y comprobar la no disponibilidad de la aeronave referenciada.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Cada incidencia referencia una aeronave y sus estados válidos son Abierta o Cerrada.
- Una incidencia abierta es Bloqueante o No bloqueante. Si es bloqueante, la aeronave queda No disponible.
- No se incorpora un identificador interno de incidencia.

## RF-10

- **Nombre:** Modificar incidencia operativa
- **Prioridad:** Media
- **Actor:** Responsable de Operaciones y Responsable de Mantenimiento

Modificar una incidencia operativa manteniendo las reglas de estado y bloqueo confirmadas.

- **Dependencias:** RF-09; la recuperación de disponibilidad se tramita por RF-14.
- **Módulos previstos:** `dominio/incidencia.py`, `aplicacion/incidencias.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-10: cerrar una incidencia bloqueante y comprobar que la aeronave no pasa automáticamente a Disponible.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Una incidencia abierta y bloqueante mantiene la aeronave No disponible.
- Cerrar una incidencia no recupera automáticamente la disponibilidad de la aeronave.
- Los campos editables y las transiciones no descritas quedan pendientes de concretar.

## RF-11

- **Nombre:** Consultar incidencias operativas
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones y Responsable de Mantenimiento; Piloto solo a través de Operaciones y con permiso

Consultar las incidencias operativas según el alcance de cada actor.

- **Dependencias:** RF-09 para disponer de incidencias.
- **Módulos previstos:** `aplicacion/incidencias.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-11: comprobar la consulta de Operaciones y Mantenimiento y verificar que no se ofrece consulta directa al piloto.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Operaciones y Mantenimiento pueden realizar la consulta.
- Un piloto solo obtiene acceso a través de Operaciones y con permiso; no se añade login ni consulta directa para ese actor.
- El alcance de filtros y el mecanismo de permiso quedan pendientes de concretar.

## RF-12

- **Nombre:** Consultar estado de la misión
- **Prioridad:** Alta
- **Actor:** Responsable de Operaciones y Piloto

Conservar la consulta de estado con la formulación validada en Hito 1, sin definir un modelo de estados.

- **Dependencias:** RF-05 para la misión que se consulta.
- **Módulos previstos:** `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-12: tras concretar la consulta, verificar la información acordada para ambos actores sin introducir estados nuevos.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- La consulta está prevista para Operaciones y Piloto, sin añadir estados, fechas, horas ni identificadores internos.
- El significado de «estado», la información que se devuelve y cómo se selecciona la misión quedan pendientes de validación antes de programar.

## RF-13

- **Nombre:** Consultar registro de pilotos y aeronaves
- **Prioridad:** Media
- **Actor:** Responsable de Operaciones y Piloto

Consultar el registro de pilotos y aeronaves con los datos que se validen para ambos actores.

- **Dependencias:** RF-01 y RF-03.
- **Módulos previstos:** `aplicacion/pilotos.py`, `aplicacion/aeronaves.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-13: consultar ambos registros con datos ficticios y verificar los campos acordados sin publicar IDs reales.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Operaciones y Piloto pueden consultar ambos registros.
- El ID del piloto se trata como sensible; los campos que se muestran, los filtros y el tratamiento de retirados se validarán sin ampliar el alcance.

## RF-14

- **Nombre:** Autorizar disponibilidad de aeronave
- **Prioridad:** Alta
- **Actor:** Responsable de Mantenimiento

Autorizar expresamente la recuperación de disponibilidad de una aeronave cuando no queden incidencias abiertas bloqueantes.

- **Dependencias:** RF-01 y comprobación de incidencias incorporadas por RF-09/RF-10.
- **Módulos previstos:** `dominio/aeronave.py`, `aplicacion/aeronaves.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-14: probar autorización válida y rechazar con un bloqueo abierto o mediante Operaciones.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- Solo Mantenimiento puede autorizar la recuperación. Operaciones no puede ejecutar RF-14.
- Si queda alguna incidencia abierta bloqueante, se rechaza la recuperación.
- Sin bloqueantes abiertas, la recuperación requiere la autorización explícita de Mantenimiento.

## RF-15

- **Nombre:** Entrenamiento autónomo
- **Prioridad:** Alta propuesta
- **Actor:** Responsable de Operaciones, en RF-05; actor independiente no confirmado

Modalidad de misión de entrenamiento compuesta por alumno y aeronave.

- **Dependencias:** RF-05 y RF-07; la prioridad es propuesta.
- **Módulos previstos:** `dominio/mision.py`, `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-15: verificar la composición y las asignaciones del entrenamiento autónomo.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- EntrenamientoAutonomo especializa Mision y exige alumno y aeronave.
- No incluye instructor ni incorpora estados, fechas, horas o identificador interno.

## RF-16

- **Nombre:** Entrenamiento supervisado
- **Prioridad:** Alta propuesta
- **Actor:** Responsable de Operaciones, en RF-05; actor independiente no confirmado

Modalidad de misión de entrenamiento compuesta por alumno, aeronave e instructor obligatorio.

- **Dependencias:** RF-05, RF-07 y RF-08; la prioridad es propuesta.
- **Módulos previstos:** `dominio/mision.py`, `aplicacion/misiones.py`.
- **Implementación:** Pendiente.
- **Pruebas:** Pendiente. CP-16: comprobar las tres asignaciones y que no se admite una misión supervisada sin instructor.
- **Evidencia funcional:** No disponible.

**Criterios de aceptación**

- EntrenamientoSupervisado especializa Mision y exige alumno, aeronave e instructor.
- No puede convertirse en autónomo ni incorporar estados, fechas, horas o identificador interno.
