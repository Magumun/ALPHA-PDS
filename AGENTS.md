# AGENTS.md — ALPHA-PDS / SIGEA

## Contexto y alcance
- SIGEA es la aplicación del proyecto académico PDS del equipo ALPHA. El Hito 2 actualiza los requisitos, el diagrama e implementa el sistema en Python con arquitectura hexagonal.
- Fuente compartida: [FEATURES.md](FEATURES.md), [reglas funcionales](docs/requisitos/reglas_funcionales.md), [matriz de trazabilidad](docs/requisitos/matriz_trazabilidad.md) y [plan](PLAN.md). Notion es privado: solo consultarlo con autorización; no publicar enlaces privados, memorias personales ni conversaciones.
- Los 16 RF son vinculantes. No añadir prestaciones, campos, estados, actores, permisos ni reglas de negocio sin aprobación explícita de Marcos. Consultar cualquier ambigüedad funcional antes de tocar código.

## Reglas que deben conservarse
- Aeronave: matrícula, modelo y estado (Disponible, No disponible, En mantenimiento). No asignar aeronaves retiradas o no disponibles a nuevas misiones.
- Piloto: nombre, rango e ID sensible. Alumno e Instructor heredan de Piloto; validar tipos en ejecución. Pilotos retirados no se asignan a nuevas misiones. No exponer ID en consultas, tablas, selectores ni mensajes.
- Mision es base de EntrenamientoAutonomo (alumno y aeronave disponible) y EntrenamientoSupervisado (además, instructor obligatorio). RF-06 sustituye asignaciones sin cambiar modalidad; validar todos los reemplazos antes de modificar. No añadir fecha, hora, identificador interno, estados propios ni Iniciar misión.
- Incidencia referencia aeronave, estado Abierta/Cerrada y clasificación Bloqueante/No bloqueante cuando abierta. No añadir ID interno ni duplicar estado de aeronave. Incidencia abierta bloqueante marca No disponible; resolverla no devuelve disponibilidad automáticamente. Solo Mantenimiento autoriza la recuperación si no quedan abiertas bloqueantes.
- Actores: Operaciones (aeronaves, pilotos, misiones, incidencias); Mantenimiento (incidencias y RF-14); Piloto (RF-12 y RF-13, RF-11 mediado por Operaciones). Selección inicial de perfil sin autenticación ni cuentas. Conservar datos en memoria al cambiar perfil y mantener los permisos en los servicios.

## Arquitectura y entorno
- `dominio/`: entidades y reglas, sin dependencia de GUI ni almacenamiento.
- `puertos/`: contratos ABC. `aplicacion/`: servicios inyectados, permisos y coordinación.
- `adaptadores/persistencia/`: repositorios en memoria. `adaptadores/gui/`: entrada PySide6; no acceder directamente a repositorios. `main.py`: composición.
- Python 3.12, español, UTF-8, nombres claros y convenciones de Python. Utilizar exclusivamente `.venv` para instalar, ejecutar y probar. No modificar Python global.
- Dependencias: `requirements.txt` (ejecución), `requirements-dev.txt` (pruebas y Ruff), `requirements-build.txt` (compilación). Consultar [COMPILACION.md](COMPILACION.md). No modificar el ejecutable sin recompilarlo y verificarlo.
- Pruebas existentes de SIGEA en `tests/test_*.py` (unittest); infraestructura en su estructura existente. Ejecutar las dos suites y Ruff según README; no cambiar tests para ocultar fallos.

## Trabajo y entrega
1. Consultar alcance, requisitos y plan. Antes de una nueva fase, exponer cambios, RF afectados y verificación; obtener aprobación expresa.
2. Trabajar desde copia local y rama propia; revisar `git status`, diffs y pruebas, conservar historial y cambios ajenos. No usar operaciones destructivas de Git.
3. Mantener documentación, criterios y trazabilidad coherentes con el código real; no declarar pruebas o verificaciones no ejecutadas. Diferenciar los resultados de Codex de las comprobaciones independientes.
4. Evitar datos reales de pilotos/aeronaves, secretos, credenciales, entornos virtuales, cachés y archivos temporales. No modificar visibilidad ni permisos del repositorio.
5. Presentar archivos, decisiones, pruebas y pendientes al finalizar; no iniciar nuevas funcionalidades por iniciativa propia.

El flujo de integración se describe en [CONTRIBUTING.md](CONTRIBUTING.md).
