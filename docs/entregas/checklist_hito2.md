# Lista de entrega del Hito 2

**Fecha comunicada:** domingo 13 de diciembre de 2026 por la noche. Confirmar la hora exacta en el canal oficial de la asignatura.

## Antes de cerrar el informe

- [x] Documentar los 16 RF, su numeración, prioridad y trazabilidad.
- [x] Incorporar el [diagrama de casos de uso validado de Hito 2](../diagramas/README.md).
- [x] Documentar la [arquitectura hexagonal](../arquitectura/arquitectura_hexagonal.md) y el [plan de fases](../../PLAN.md).
- [x] Confirmar que código, pruebas y [ejecutable SIGEA.exe](../../dist/SIGEA.exe) están en `main` tras integrar la [PR #17](https://github.com/Magumun/ALPHA-PDS/pull/17).
- [x] Registrar resultados comunicados por Codex: 63 pruebas de SIGEA y 12 de infraestructura superadas en Windows.
- [x] Comprobar que la [última CI de la PR](https://github.com/Magumun/ALPHA-PDS/actions/runs/49116723440) y la [CI de `main`](https://github.com/Magumun/ALPHA-PDS/actions/runs/49116834563) pasaron.
- [x] Repetir unittest, Pytest y Ruff en la copia de revisión: 63 pruebas de SIGEA, 75 totales y Ruff sin incidencias. Consultar el [plan y resultados de pruebas](../pruebas/plan_pruebas.md).
- [x] Comprobar la bienvenida, las pantallas de los tres perfiles y la vuelta al selector en una prueba de arranque desde el código fuente.
- [x] Comprobar que el [repositorio](https://github.com/Magumun/ALPHA-PDS) se puede abrir sin iniciar sesión: GitHub lo muestra como público el 13/12/2026.
- [ ] Contrastar el informe con el Hito 1 y la plantilla del profesor.
- [ ] Confirmar con Marcos cómo explicar la etiqueta «Admin» del diagrama: corresponde al perfil de Operaciones, no a una cuenta ni a autenticación. No sustituir el diagrama validado sin aprobación.
- [ ] Confirmar la visibilidad que exige el profesor. Si se restringe el acceso, verificarlo con la cuenta del profesor.
- [ ] Contrastar los criterios de aceptación y las evidencias individuales antes de cerrar las 16 Issues y el hito; siguen abiertos.
- [ ] Verificar el ejecutable en un Windows sin Python instalado.
- [ ] Revisar la atribución real del trabajo, evidencias y recuento de palabras de los borradores.
- [ ] Confirmar carga, versión final enviada y justificante de entrega.

## Borrador: metodología y reparto de tareas

El equipo ALPHA adoptó un planteamiento iterativo e incremental, organizando el desarrollo de SIGEA en fases acotadas, con revisión del alcance y comprobaciones antes de pasar a la siguiente. El flujo previsto utiliza GitHub Issues y un tablero Kanban con cuatro estados: Pendiente, En curso, En revisión y Completada. Conviene contrastar el uso efectivo del tablero con las evidencias antes de cerrar el informe. El repositorio compartido recoge los requisitos, los criterios de aceptación y la información técnica necesaria para colaborar.

El reparto inicial contempló a Manuel en infraestructura y configuración del repositorio, a Marcos en diseño técnico e implementación, y a Pablo y Miguel Ángel en documentación e informes, sin excluir la participación de todos en el desarrollo. El informe definitivo debe reflejar la contribución efectiva de cada integrante, no solo este reparto previsto.

La integración se prepara en una rama independiente y se revisa mediante Pull Request. Las comprobaciones automáticas y la revisión del diff permiten incorporar los cambios de manera controlada, conservando el historial previo del equipo.

## Borrador: proceso de desarrollo y arquitectura

El desarrollo parte del catálogo funcional del Hito 1 y de las correcciones del cliente y del profesor, que dieron lugar a los dieciséis requisitos del Hito 2. Se ha actualizado el diagrama de casos de uso y se han conservado los identificadores de los requisitos, vinculándolos a comprobaciones del dominio y los servicios.

SIGEA se ha implementado en Python con arquitectura hexagonal. El dominio agrupa aeronaves, pilotos, misiones e incidencias y sus invariantes. Los puertos definen los contratos de almacenamiento; el adaptador de persistencia en memoria los implementa y los servicios coordinan casos de uso y permisos. La interfaz gráfica Qt consulta estos servicios sin acceder directamente a los repositorios. El punto de entrada compone las dependencias. La selección de perfil no es una autenticación y la información solo se conserva durante la sesión.

El proceso se dividió en dominio, puertos, adaptadores en memoria, servicios, interfaz y empaquetado. Se generó un ejecutable Windows con PyInstaller. Codex volvió a ejecutar las comprobaciones tras la integración: 75 pruebas superadas y Ruff sin incidencias. GitHub Actions también pasó en la Pull Request y en la rama principal. Quedan por comprobar el ejecutable en un Windows sin Python y los criterios de aceptación que no cubren las pruebas automatizadas.

Referencias: [requisitos](../../FEATURES.md), [metodología](../metodologia/metodologia.md), [arquitectura](../arquitectura/arquitectura_hexagonal.md), [diagramas](../diagramas/README.md), [plan de pruebas](../pruebas/plan_pruebas.md) y [evidencias de infraestructura](../repositorio/07_evidencias.md).
