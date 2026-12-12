# Lista de entrega del Hito 2

**Fecha comunicada:** domingo 13 de diciembre de 2026 por la noche. Antes de entregar, confirma la hora exacta en el canal oficial de la asignatura.

## Revisión antes de cerrar el informe

- [x] Registrar los 16 RF con su numeración, prioridad, alcance y trazabilidad inicial.
- [ ] Contrastar los cambios de requisitos que se describan en el informe con la versión validada de Hito 1.
- [ ] Revisar con Marcos qué diagramas se han modificado. Adjuntar la copia autorizada del diagrama de casos de uso si la plantilla la requiere, sin sustituir el original por un rediseño.
- [x] Anotar el enlace al [repositorio privado ALPHA-PDS](https://github.com/Magumun/ALPHA-PDS).
- [ ] Verificar por el canal oficial que el profesor puede acceder al material que se le entrega; no convertir el repositorio en público.
- [x] Preparar los dos borradores de texto que figuran a continuación.
- [ ] Actualizar los borradores con el trabajo que el equipo haya realizado y pueda acreditar en el momento de entregar. Ajustar el recuento tras la edición final.
- [ ] Revisar las [evidencias del repositorio](../repositorio/07_evidencias.md), ocultar datos sensibles en las capturas y comprobar el formato oficial.
- [ ] Confirmar carga, versión final enviada y justificante de entrega.

## Borrador: metodología y reparto de tareas

El equipo ALPHA propone un desarrollo iterativo e incremental, apoyado en un tablero Kanban con cuatro estados: Pendiente, En curso, En revisión y Completada. Cada incremento aborda un conjunto acotado de requisitos y se revisa antes de incorporarlo a la rama principal. GitHub Issues centraliza el trabajo técnico y relaciona cada requisito con sus criterios de aceptación y pruebas previstas. Notion se reserva para la planificación académica y no se replica su contenido privado.

El reparto inicial distingue responsabilidades, sin excluir a nadie de la programación. Manuel se ocupa de la infraestructura y la configuración del repositorio. Marcos coordina el diseño técnico e iniciará el dominio cuando se autorice esa fase. Pablo y Miguel Ángel se centran en la documentación y los informes. Los cuatro integrantes participarán en el desarrollo y acordarán la asignación de las tareas pendientes.

Para contribuir, cada integrante prepara una rama temporal, abre una Pull Request y comprueba el diff y los resultados de la integración continua antes de integrar. La revisión de otro compañero es recomendable, pero no se exige una aprobación individual.

## Borrador: proceso de desarrollo y arquitectura

El trabajo parte de los dieciséis requisitos funcionales y del diagrama de casos de uso validados en el Hito 1. Para el Hito 2 se ha preparado un repositorio privado con documentación, trazabilidad y una base común en Python. La matriz conserva los identificadores y las prioridades originales, y vincula cada requisito con una comprobación prevista. Los casos funcionales siguen pendientes: las pruebas iniciales comprueban la estructura y la configuración, no el comportamiento de una aplicación.

El diseño adopta una arquitectura hexagonal. El dominio contendrá las entidades e invariantes sin depender de la interfaz, el almacenamiento o los servicios. La capa de aplicación coordinará los casos de uso mediante contratos de repositorio que recibirá por inyección de dependencias. Los adaptadores de entrada utilizarán los servicios, y los de salida implementarán los contratos. El futuro punto de entrada se limitará a componer las dependencias. Por ahora no se ha elegido framework gráfico; la persistencia en memoria se propone para una primera iteración.

El plan separa dominio, puertos y adaptadores, servicios, interfaz, integración y entrega. Antes de integrar un cambio se revisa su alcance, se ejecutan Ruff y Pytest y se actualizan las evidencias pertinentes. Así se distingue qué se ha diseñado, qué se ha implementado y qué se ha comprobado.

Referencias: [requisitos](../../FEATURES.md), [metodología y flujo Kanban](../metodologia/metodologia.md), [arquitectura y diagrama](../arquitectura/arquitectura_hexagonal.md), [diagramas disponibles](../diagramas/) y [plan de pruebas](../pruebas/plan_pruebas.md).
