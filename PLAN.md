# Plan incremental de ALPHA-PDS — SIGEA

Hito 2: **13 de diciembre de 2026**. El desarrollo se realizó en fases incrementales, con revisión del alcance previa a cada fase y validación de resultados. El proyecto académico conserva los 16 RF acordados y el diagrama validado; SIGEA es el nombre de la aplicación.

| Fase | Alcance | Estado y evidencia |
| --- | --- | --- |
| 0 | Infraestructura, entorno virtual y AGENTS.md | Preparada por el equipo. La configuración inicial fue privada; el repositorio figura como público el 13/12/2026. 12 pruebas de infraestructura superadas según Codex en la integración. |
| 1 | Entidades y reglas del dominio | Implementada; 24/24 pruebas de dominio. |
| 2 | Contratos de repositorio ABC | Implementada; 24 pruebas de dominio y 4 comprobaciones puntuales de contratos. |
| 3 | Adaptadores de persistencia en memoria | Implementada; 34/34 pruebas acumuladas. |
| 4 | Servicios de aplicación y permisos | Implementada; 60/60 pruebas acumuladas. |
| 5 | GUI PySide6, bienvenida y perfiles | Implementada; 63/63 pruebas, comprobación de perfiles, teclado y conservación de datos de sesión. |
| 6 | Integración, empaquetado y verificación | Ejecutable Windows x64 generado; 63/63 pruebas y comprobación manual de flujos seleccionados. |

Los recuentos son acumulados, no sumables. La fase 0 de infraestructura tuvo su propio plan y evidencias: [registro de infraestructura](docs/repositorio/07_evidencias.md). Los resultados de las fases 2 a 6 proceden de los informes de Codex; no equivalen a una nueva ejecución independiente.

## Integración en el repositorio compartido

- [x] Incorporar código, pruebas, recursos y archivos de compilación en `integracion-sigea` (commit fcd516d).
- [x] Ejecutar las 63 pruebas de SIGEA y 12 de infraestructura según el informe de integración.
- [x] Comprobar Ruff, formato y Pytest en [CI de `main`](https://github.com/Magumun/ALPHA-PDS/actions/runs/49116834563).
- [x] Confirmar que la [PR #17](https://github.com/Magumun/ALPHA-PDS/pull/17) se fusionó en `main` y que su última ejecución de CI fue satisfactoria.
- [ ] Completar la trazabilidad individual RF/CP/evidencia y revisar el material académico.
- [ ] Confirmar la visibilidad exigida para la entrega. El enlace se ha podido abrir sin iniciar sesión; comprobar de nuevo el acceso si cambia la configuración.
- [ ] Verificar en un Windows sin Python instalado cuando haya equipo disponible. No se dispone actualmente; no se declara superada esta comprobación.

## Cierre académico

Consolidar la actualización de requisitos, el diagrama de casos de uso definitivo, la metodología y reparto de trabajo, la explicación de arquitectura e implementación y el enlace al repositorio. Seguir la [lista de entrega Hito 2](docs/entregas/checklist_hito2.md) y las instrucciones del profesor. No incorporar nuevas funciones, actores, estados ni reglas por iniciativa del agente.
