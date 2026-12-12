# Evidencias de la Fase 0

Fecha de trabajo: **12 de diciembre de 2026**. Responsable de la aportación: **Manuel**, con apoyo de Codex en la preparación y verificación técnica. Solo se registran observaciones reales; no se adjuntan capturas simuladas.

| Fecha | Acción realizada | Responsable | Resultado observado | Evidencia | Enlace o captura | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| 12/12/2026 | Inspeccionar e inicializar Git local | Manuel | Se creó un repositorio independiente en `main`, sin incorporar archivos del repositorio superior. | `git rev-parse --show-toplevel`; `git status --short --branch`. | Captura académica por obtener. | Completado |
| 12/12/2026 | Crear y comprobar el repositorio remoto | Manuel | La cuenta personal autenticada es la propietaria; repositorio privado, `main`, Issues y Actions habilitados. | Metadatos de GitHub y consulta de permisos de Actions. | [Repositorio](https://github.com/Magumun/ALPHA-PDS) | Completado |
| 12/12/2026 | Verificar identificadores de extensiones | Manuel | Python, Pylance, Ruff y GitHub Pull Requests devuelven fichas válidas del Marketplace. | Respuestas HTTP 200 para los cuatro identificadores. | [Extensiones compartidas](../../.vscode/extensions.json) | Completado |
| 12/12/2026 | Comprobar referencias de GitHub Actions | Manuel | Se identificaron los commits de checkout v6 y setup-python v6 en sus referencias oficiales. | Configuración con referencias fijas. | [Flujo de CI](../../.github/workflows/ci.yml) | Completado |
| 12/12/2026 | Preparar el entorno en PowerShell y Bash | Manuel | PowerShell creó y reutilizó el entorno local con Python 3.13.15. Git Bash reutilizó ese entorno y creó otro temporal con Python 3.12.16; la segunda ejecución conservó las dependencias. | Salidas de los scripts y de `pip`: Pytest 8.4.2, Ruff 0.14.10 y PyYAML 6.0.3. | [Preparación del entorno](03_entorno_desarrollo.md) | Completado |
| 12/12/2026 | Verificar configuración, documentos y paquetes | Manuel | Con Python 3.12.16: Ruff sin errores, formato conforme y 12 pruebas de infraestructura superadas. Se comprobaron los enlaces relativos, los archivos YAML y la ausencia de lógica de negocio. | Salida de Ruff y Pytest, revisión documental y de los archivos que se van a versionar. | [Pruebas de infraestructura](../../tests/infraestructura/test_proyecto.py) | Completado |
| 12/12/2026 | Crear las tareas técnicas del Hito 2 | Manuel | 16 Issues para RF-01 a RF-16, sin asignar; 12 etiquetas específicas y el hito con fecha 13/12/2026. | Metadatos de GitHub y referencias registradas en la matriz. | [Issues](https://github.com/Magumun/ALPHA-PDS/issues) · [Etiquetas](https://github.com/Magumun/ALPHA-PDS/labels) · [Hito](https://github.com/Magumun/ALPHA-PDS/milestone/1) | Completado |
| — | Dar acceso al equipo | Manuel | No se han enviado invitaciones. | Faltan los nombres de usuario exactos y la confirmación de Manuel. | Captura cuando se autorice. | Pendiente |
| — | Verificar los RF funcionales | Equipo | No hay implementación funcional ni pruebas ejecutadas. | Casos CP-01 a CP-16 previstos. | [Matriz de trazabilidad](../requisitos/matriz_trazabilidad.md) | Pendiente |

## Capturas útiles para el informe

1. **Portada de GitHub:** nombre ALPHA-PDS, distintivo **Private**, rama `main` y árbol de archivos. Evita mostrar otras cuentas o proyectos.
2. **Colaboración:** ajustes de acceso y, cuando estén autorizadas, invitaciones o acceso de los compañeros. Oculta correos, credenciales y datos innecesarios.
3. **Entorno y comprobaciones:** intérprete de `.venv` seleccionado en VS Code, versiones y terminal con Ruff y Pytest. Recorta las rutas personales.
4. **CI:** ejecución real en GitHub Actions, commit y pasos visibles; si hay un fallo, no simules un resultado satisfactorio.
5. **Trazabilidad:** lista de las 16 Issues, detalle de una ficha con criterios y listas de comprobación, etiquetas, hito y tablero si está disponible.
6. **Historial y estructura:** commit de infraestructura, carpetas de la arquitectura y vista de una Pull Request real cuando exista. No generes una PR ficticia solo para la captura.
