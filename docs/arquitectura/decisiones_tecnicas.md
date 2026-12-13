# Decisiones técnicas

| Decisión | Estado | Motivo y efecto |
| --- | --- | --- |
| Arquitectura hexagonal | Confirmada; estructura preparada | Permite probar reglas sin interfaz ni almacenamiento. Los servicios conocen los contratos, no los adaptadores concretos. |
| Python 3.12 como referencia | Referencia de trabajo adoptada en herramientas y CI | Base común de sintaxis y compatibilidad; otras versiones se prueban y documentan por separado. |
| Entorno virtual, Ruff y Pytest | Configurados en la Fase 0 | Aíslan las dependencias de desarrollo y ofrecen comprobaciones repetibles antes de integrar cambios. |
| Almacenamiento en memoria | Propuesta para la Fase 2 | Facilita la primera iteración y las pruebas sin desplegar una base de datos. No define una solución de persistencia definitiva. |
| Framework gráfico | No elegido | Separar los servicios de la interfaz permite decidirlo cuando se conozcan las necesidades reales del adaptador. |
| Raíz de composición | Pendiente | Tendrá sentido cuando haya dependencias reales que conectar; no se añade un punto de entrada provisional. |
| Ramas y Pull Requests | Flujo de colaboración acordado | Deja un registro revisable sin imponer revisores obligatorios. El repositorio se creó como privado; la revisión del 13/12/2026 constató que GitHub lo muestra como público. |

Las decisiones que afecten a arquitectura o alcance necesitan acuerdo del equipo. Las ambigüedades funcionales se contrastan con Marcos antes de implementar. Los criterios de partida están en el [registro de requisitos](../../FEATURES.md), no en prototipos ni en ejemplos de esta documentación.
