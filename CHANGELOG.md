# Registro de cambios

## Sin versión publicada

### SIGEA — Hito 2 (fases 1–6)

- Dominio: aeronaves, pilotos (alumnos e instructores), misiones autónomas y supervisadas e incidencias operativas.
- Puertos de repositorio e implementación en memoria, sin identificadores internos para misiones ni incidencias.
- Servicios de aplicación para los RF-01 a RF-16, permisos de los tres actores y protección del ID de piloto en las consultas.
- Interfaz gráfica Qt con selección de perfil, navegación según los permisos y conservación de los datos durante la sesión.
- Empaquetado Windows x64: SIGEA.exe, icono, recursos y guía de compilación mediante PyInstaller.
- Documentación de requisitos, diagrama validado, trazabilidad, arquitectura, pruebas y plan de desarrollo actualizados.
- Codex comunicó 63 pruebas de SIGEA y 12 de infraestructura superadas. La fusión queda sujeta a las comprobaciones CI; no se ha verificado el ejecutable en un Windows sin Python.

### Fase 0 — Infraestructura

- Base de trabajo en Python, estructura para arquitectura hexagonal, preparación de entorno y comprobaciones de infraestructura.
- Guías de colaboración, plantillas de Issues y Pull Requests, y documentación técnica para el Hito 2.
- Registro de alcance y matriz para RF-01 a RF-16. No se añadió implementación funcional en esta fase.

El [registro de evidencias](docs/repositorio/07_evidencias.md) contiene el estado de las comprobaciones y de los servicios remotos.
