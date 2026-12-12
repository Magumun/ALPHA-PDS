# ALPHA-PDS

Proyecto académico de la asignatura **Proceso de Desarrollo de Software (PDS)**. El equipo ALPHA prepara un sistema de gestión de un escuadrón operativo para trabajar con aeronaves, pilotos, misiones de entrenamiento e incidencias de acuerdo con los requisitos aprobados.

**Estado: Fase 0 — Infraestructura. La aplicación está pendiente de implementación.** No hay interfaz gráfica, base de datos ni punto de entrada. Las comprobaciones actuales prueban el repositorio y su configuración, no los 16 requisitos funcionales.

## Contexto y objetivos

El Hito 1 documentó los requisitos y el modelado (18,25/20). El Hito 2, **Metodología e implementación**, tiene prevista su entrega el **domingo 13 de diciembre de 2026 por la noche**. Esta fase deja una base común para que los cuatro integrantes puedan programar, probar y revisar cambios sin depender de un único equipo.

| Integrante | Responsabilidades previstas |
| --- | --- |
| Manuel | Configuración del repositorio, infraestructura y desarrollo |
| Marcos | Diseño técnico, implementación inicial y desarrollo |
| Pablo | Documentación, informes y desarrollo |
| Miguel Ángel | Documentación, informes y desarrollo |

## Arquitectura hexagonal

La interfaz invocará servicios de aplicación; estos coordinarán el dominio y utilizarán contratos de repositorio inyectados. El dominio no conocerá la interfaz ni el almacenamiento. Los adaptadores de salida implementarán los contratos. El futuro punto de entrada conectará las piezas, sin lógica de negocio.

```mermaid
flowchart LR
    GUI["Adaptador de entrada: interfaz gráfica"] --> APP["Aplicación: servicios"]
    APP --> DOM["Dominio: entidades e invariantes"]
    APP --> P["Puertos: contratos de repositorio"]
    PER["Adaptador de salida: almacenamiento"] -->|implementa| P
    M["Composición futura: main.py"] -.-> GUI
    M -.-> APP
    M -.-> PER
```

Consulta el [diseño técnico y los módulos previstos](docs/arquitectura/arquitectura_hexagonal.md). El diagrama describe el diseño; no representa funcionalidades implementadas.

| Ruta | Contenido actual |
| --- | --- |
| `dominio/`, `aplicacion/`, `puertos/` | Paquetes preparados, sin implementación de negocio |
| `adaptadores/gui/`, `adaptadores/persistencia/` | Paquetes reservados para entrada y salida |
| `tests/` | Comprobaciones de infraestructura y espacios para futuras pruebas |
| `docs/` | Requisitos, arquitectura, diagramas, metodología, repositorio, pruebas y entrega |
| `.github/`, `.vscode/`, `scripts/` | Automatización, plantillas, editor y preparación del entorno |

## Primer día

**Herramientas:** Git, Python **3.12** como referencia, Pytest y Ruff. VS Code es el editor recomendado; GitHub aloja el repositorio y ejecuta la integración continua. GitHub Desktop es opcional.

1. Instala [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) y, si vas a utilizarlo, [VS Code](https://code.visualstudio.com/). En Linux puede hacer falta el paquete `python3-venv` de la distribución.
2. Acepta la invitación de GitHub. Abre [ALPHA-PDS en GitHub](https://github.com/Magumun/ALPHA-PDS) con la cuenta invitada y clona el repositorio. Abre en VS Code la carpeta clonada, no su carpeta superior.

   ```text
   git clone https://github.com/Magumun/ALPHA-PDS.git
   cd ALPHA-PDS
   ```

3. Desde la raíz de la copia local, prepara el entorno:

   **Windows (PowerShell)**

   ```powershell
   .\scripts\preparar_entorno.ps1
   ```

   **Linux/macOS (Bash) o Git Bash en Windows**

   ```bash
   bash scripts/preparar_entorno.sh
   ```

4. En VS Code, abre la paleta con **Ctrl+Mayús+P** (o **Cmd+Mayús+P** en macOS), elige **Python: Select Interpreter** y selecciona `.venv`. Si no aparece, indica `.venv/Scripts/python.exe` en Windows o `.venv/bin/python` en Linux/macOS. Las extensiones de Python, Pylance, Ruff y GitHub Pull Requests se recomiendan, no se imponen.

## Comprobaciones

Usa una terminal nueva de VS Code con `.venv` activo. Si no está activo, sustituye `python` por la ruta relativa al intérprete indicado en el paso anterior.

```text
python -m ruff check .
python -m ruff format --check .
python -m pytest
```

Las mismas comprobaciones se ejecutan con Python 3.12 al subir a `main` y al abrir o actualizar una Pull Request hacia `main`. El [registro de evidencias](docs/repositorio/07_evidencias.md) distingue resultados observados y verificaciones pendientes.

## Cómo contribuir

Actualiza `main`, crea una rama por tarea, revisa los cambios y abre una Pull Request. El equipo puede revisar de manera voluntaria; no se exige la aprobación de Manuel para integrar cambios. Consulta [CONTRIBUTING](CONTRIBUTING.md) para el procedimiento por terminal o GitHub Desktop.

- [Manual desde cero](docs/repositorio/02_manual_github_principiantes.md) y [entorno de desarrollo](docs/repositorio/03_entorno_desarrollo.md).
- [Plan por fases](PLAN.md) y [metodología de trabajo](docs/metodologia/metodologia.md).
- [Registro de los 16 requisitos](FEATURES.md), [matriz de trazabilidad](docs/requisitos/matriz_trazabilidad.md) y [plan de pruebas](docs/pruebas/plan_pruebas.md). Todos los RF están pendientes de implementación y de prueba.
- [Guía de Codex](AGENTS.md) y [material para el Hito 2](docs/entregas/checklist_hito2.md).

Por ahora no se ha elegido framework gráfico. El almacenamiento en memoria es una propuesta para una futura iteración. El diagrama de casos de uso validado se mantiene en su fuente autorizada; no se ha reemplazado.
