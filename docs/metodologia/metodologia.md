# Metodología iterativa e incremental

Utilizaremos incrementos pequeños revisables, con GitHub Issues para el trabajo técnico y un tablero Kanban para visualizarlo. Notion se conserva como fuente privada de planificación académica: no se duplican en GitHub materiales de clase, informes en elaboración ni información confidencial.

| Columna | Cuándo entra una Issue | Cuándo sale |
| --- | --- | --- |
| Pendiente | Está registrada con alcance y dependencias; todavía no se trabaja en ella. | Se han acordado su alcance y quién la aborda. |
| En curso | Se está preparando en una rama temporal. | Hay una PR o material revisable, con comprobaciones indicadas. |
| En revisión | El cambio está disponible para revisar su diff, criterios y pruebas. | Se integra con comprobaciones satisfactorias o vuelve a En curso si requiere cambios. |
| Completada | Está integrada o resuelta y se ha registrado la evidencia que corresponda. | Solo se reabre si queda trabajo contrastable pendiente. |

```mermaid
flowchart LR
    P["Pendiente"] -->|acordar alcance| E["En curso"]
    E -->|abrir PR y ejecutar comprobaciones| R["En revisión"]
    R -->|corregir| E
    R -->|integrar y registrar evidencia| C["Completada"]
```

Las dudas bloqueantes se anotan en su Issue sin fabricar una columna adicional. Se utiliza una Issue por requisito y se abre una tarea de apoyo solo si el trabajo es distinto. No se asigna a nadie sin acordar el reparto. Una tarjeta completada de infraestructura no significa que se haya verificado un RF.

## Reparto inicial previsto

- **Manuel:** repositorio, infraestructura y desarrollo.
- **Marcos:** diseño técnico, arranque de la implementación del dominio cuando se autorice y desarrollo.
- **Pablo y Miguel Ángel:** documentación, informes y desarrollo.

El reparto es orientativo. Los cuatro contribuirán al código, y el informe solo atribuirá tareas realizadas cuando existan evidencias.

Consulta las [definiciones del seguimiento de GitHub](backlog_github.md), el [plan incremental](../../PLAN.md) y el [flujo de contribución](../../CONTRIBUTING.md).
