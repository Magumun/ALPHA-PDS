# Plan incremental de ALPHA-PDS

Hito 2: **13 de diciembre de 2026**. Las fases son incrementos revisables, no estimaciones ni compromisos individuales. Un requisito no pasa a verificado hasta que su caso de prueba tenga un resultado observable y trazable.

## Fase 0. Infraestructura

**Estado:** Infraestructura preparada, publicada y verificada. El tablero de Projects no se ha podido comprobar por falta de acceso. Las invitaciones quedan pendientes de la confirmación de Manuel. No se ha iniciado la Fase 1.

- **Objetivo y alcance:** Git local, repositorio privado, entorno compartido, estructura hexagonal sin negocio, documentación y organización técnica.
- **Dependencias:** alcance validado en Hito 1 y acceso autorizado a la cuenta propietaria para las tareas remotas.
- **Tareas:**
  - [x] Inspeccionar la carpeta de trabajo, herramientas y referencia de requisitos.
  - [x] Inicializar un repositorio local independiente en `main`.
  - [x] Verificar estructura, herramientas y documentación.
  - [x] Subir a GitHub y comprobar la visibilidad privada y la ejecución de GitHub Actions.
  - [x] Verificar las 12 etiquetas, el hito y las 16 Issues.
  - [ ] Comprobar si existe un tablero Kanban técnico equivalente y preparar el tablero si el acceso lo permite.
  - [x] Registrar evidencias y dependencias manuales sin avanzar a la Fase 1.
- **Criterios de aceptación:** infraestructura reproducible, comprobaciones reales, trazabilidad de los 16 RF y ausencia de implementación funcional. Las invitaciones solo se gestionan tras obtener los usuarios exactos y la confirmación de Manuel.
- **Comprobaciones y evidencias:** revisión de Git y enlaces, Ruff, Pytest, YAML, URL privada, ejecución de CI y registro de evidencias.

## Fase 1. Dominio y entidades

**Estado:** Pendiente. No iniciada.

- **Objetivo y alcance:** representar entidades e invariantes de aeronaves, pilotos, misiones e incidencias sin entrada ni salida.
- **Dependencias:** Fase 0 y validación de ambigüedades con Marcos.
- **Tareas:**
  - [ ] Confirmar el vocabulario y las reglas aplicables a cada entidad.
  - [ ] Implementar el dominio y sus pruebas unitarias, sin llevar reglas a otras capas.
- **Criterios de aceptación:** se preservan las especializaciones y las restricciones acordadas; no se introducen estados ni identificadores prohibidos.
- **Comprobaciones y evidencias:** pruebas de invariantes y casos límite, diff de la PR y actualización de la matriz.

## Fase 2. Puertos y adaptadores en memoria

**Estado:** Pendiente. No iniciada.

- **Objetivo y alcance:** definir los contratos de repositorio y probar la propuesta de almacenamiento en memoria.
- **Dependencias:** entidades y reglas de la Fase 1, con aprobación de la propuesta de almacenamiento.
- **Tareas:**
  - [ ] Definir los contratos necesarios para los RF aprobados.
  - [ ] Implementar y probar adaptadores en memoria si se valida la propuesta.
- **Criterios de aceptación:** los contratos son independientes del almacenamiento y los adaptadores los cumplen sin introducir una base de datos.
- **Comprobaciones y evidencias:** pruebas de contrato y revisión de dependencias entre paquetes.

## Fase 3. Servicios de aplicación

**Estado:** Pendiente. No iniciada.

- **Objetivo y alcance:** coordinar los casos de uso confirmados a través del dominio y los puertos.
- **Dependencias:** fases 1 y 2, y decisiones pendientes de los RF correspondientes.
- **Tareas:**
  - [ ] Implementar servicios por incrementos pequeños y trazables.
  - [ ] Probar servicios con repositorios de prueba inyectados.
- **Criterios de aceptación:** la coordinación respeta las reglas y no instancia adaptadores concretos ni depende de una interfaz.
- **Comprobaciones y evidencias:** pruebas de coordinación, validaciones sin efectos parciales y enlaces a Issues/PR.

## Fase 4. Interfaz gráfica

**Estado:** Pendiente. No iniciada.

- **Objetivo y alcance:** ofrecer una entrada gráfica para los servicios confirmados.
- **Dependencias:** contratos de servicios estables y decisión de framework aprobada por el equipo.
- **Tareas:**
  - [ ] Aprobar las herramientas y pantallas estrictamente necesarias.
  - [ ] Construir el adaptador de entrada sin duplicar reglas.
- **Criterios de aceptación:** las pantallas usan los servicios; no hay login, gestión de usuarios ni funciones fuera de alcance.
- **Comprobaciones y evidencias:** revisión de dependencias, pruebas de interacción y capturas no sensibles.

## Fase 5. Integración y validación

**Estado:** Pendiente. No iniciada.

- **Objetivo y alcance:** componer las dependencias y verificar el comportamiento extremo a extremo acordado.
- **Dependencias:** fases 1 a 4 en el alcance que se vaya a integrar.
- **Tareas:**
  - [ ] Crear el punto de entrada cuando exista una aplicación real.
  - [ ] Ejecutar pruebas de integración y registrar resultados de los casos previstos.
- **Criterios de aceptación:** la composición no añade lógica; cada RF que se marque verificado dispone de evidencia real.
- **Comprobaciones y evidencias:** CI, pruebas integradas y resultados con datos ficticios.

## Fase 6. Documentación y entrega

**Estado:** Pendiente como fase de cierre del producto. Los borradores del Hito 2 se preparan en la Fase 0.

- **Objetivo y alcance:** presentar el alcance real, la metodología, el diseño, la implementación existente y sus evidencias.
- **Dependencias:** entrega académica y estado verificable de los incrementos incluidos.
- **Tareas:**
  - [ ] Consolidar los borradores, los diagramas autorizados y la trazabilidad.
  - [ ] Validar acceso al repositorio privado y revisar el material que se vaya a entregar.
- **Criterios de aceptación:** el informe no confunde diseño, implementación y verificación; se ajusta al formato académico.
- **Comprobaciones y evidencias:** [lista de entrega del Hito 2](docs/entregas/checklist_hito2.md), enlaces y capturas contrastados.
