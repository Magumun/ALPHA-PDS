# SIGEA — Sistema Integrado de Gestión de Escuadrón Aéreo

Proyecto académico de **Proceso de Desarrollo de Software (PDS)** del equipo ALPHA. SIGEA gestiona aeronaves, pilotos, misiones de entrenamiento e incidencias operativas conforme a los 16 requisitos funcionales acordados.

**Estado:** implementación y empaquetado realizados. La versión integrada incorpora las seis fases de desarrollo, interfaz gráfica PySide6 y el ejecutable para Windows x64. Codex informó 63 pruebas de SIGEA y 12 de infraestructura superadas; la ejecución en un Windows sin Python instalado no se ha comprobado.

## Ejecutar SIGEA

**Windows x64:** descarga [SIGEA.exe](dist/SIGEA.exe) y ábrelo con doble clic. No se necesita abrir una consola. El ejecutable incluye Qt, estilos QSS e icono propio. El funcionamiento en un equipo sin Python instalado queda sin comprobar.

La bienvenida permite seleccionar uno de los tres perfiles (no es autenticación):

- **Responsable de Operaciones:** aeronaves, pilotos, misiones e incidencias.
- **Responsable de Mantenimiento:** incidencias y autorización de disponibilidad.
- **Piloto:** consulta de aeronaves, pilotos y misiones.

Los datos se almacenan en memoria y se conservan al cambiar de perfil, pero no al cerrar la aplicación.

## Desarrollo desde el código fuente

Desde PowerShell, con Git y Python 3.12 x64 instalados:

```powershell
git clone https://github.com/Magumun/ALPHA-PDS.git
cd ALPHA-PDS
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
.\.venv\Scripts\python.exe main.py
```

En VS Code selecciona el intérprete de `.venv`. No instales dependencias en el Python global. Para reconstruir el ejecutable, consulta [COMPILACION.md](COMPILACION.md).

## Arquitectura hexagonal

```mermaid
flowchart LR
    GUI["Adaptador de entrada: PySide6"] --> APP["Aplicación: servicios"]
    APP --> DOM["Dominio: entidades e invariantes"]
    APP --> P["Puertos: contratos de repositorio"]
    PER["Adaptador de salida: memoria"] -->|implementa| P
    M["Composición: main.py"] -.-> GUI
    M -.-> APP
    M -.-> PER
```

| Ruta | Responsabilidad |
| --- | --- |
| `dominio/` | Entidades y reglas del negocio |
| `puertos/` | Contratos abstractos de repositorios |
| `aplicacion/` | Servicios, coordinación y permisos |
| `adaptadores/persistencia/` | Repositorios en memoria |
| `adaptadores/gui/` | Presentación PySide6 y navegación por perfiles |
| `main.py` | Composición e inyección de dependencias |
| `tests/` | Pruebas funcionales y de infraestructura |
| `docs/` | Requisitos, metodología y evidencias |
| `SIGEA.spec`, `requirements-build.txt` | Compilación reproducible para Windows |
| `dist/SIGEA.exe` | Ejecutable generado |

## Comprobaciones

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
```

La suite de SIGEA utiliza unittest; pytest ejecuta también las pruebas de infraestructura. La [última ejecución de la PR](https://github.com/Magumun/ALPHA-PDS/actions/runs/49116723440) y la [ejecución en el commit integrado en `main`](https://github.com/Magumun/ALPHA-PDS/actions/runs/49116834563) superaron Ruff, la comprobación de formato y Pytest. Las comprobaciones previas del ejecutable en Windows se describen en el [plan de pruebas](docs/pruebas/plan_pruebas.md); no acreditan su ejecución en un equipo sin Python.

## Documentación y colaboración

- [Requisitos funcionales](FEATURES.md) y [matriz de trazabilidad](docs/requisitos/matriz_trazabilidad.md).
- [Arquitectura](docs/arquitectura/arquitectura_hexagonal.md), [plan de fases](PLAN.md) y [metodología](docs/metodologia/metodologia.md).
- [Plan de pruebas](docs/pruebas/plan_pruebas.md), [evidencias de infraestructura](docs/repositorio/07_evidencias.md) y [entrega Hito 2](docs/entregas/checklist_hito2.md).
- [Guía de contribución](CONTRIBUTING.md) e [instrucciones para agentes](AGENTS.md).

El Hito 1 (requisitos y modelado) obtuvo 18,25/20. El Hito 2 (metodología e implementación) tiene prevista su entrega el 13 de diciembre de 2026. El equipo ALPHA está formado por Manuel (infraestructura y desarrollo), Marcos (diseño técnico e implementación), Pablo y Miguel Ángel (documentación, informes y desarrollo).

Conserva el historial, trabaja en ramas y revisa las Pull Requests antes de integrar en `main`. No incorpores nuevos requisitos, estados, autenticación ni persistencia permanente sin aprobación del cliente.
