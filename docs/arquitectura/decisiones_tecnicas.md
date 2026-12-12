# Decisiones técnicas

| Decisión | Estado | Motivo y efecto |
| --- | --- | --- |
| Arquitectura hexagonal | Confirmada; estructura preparada | Permite probar reglas sin interfaz ni almacenamiento. Los servicios conocen los contratos, no los adaptadores concretos. |
| Python 3.12 como referencia | Referencia de trabajo adoptada en herramientas y CI | Base común de sintaxis y compatibilidad; otras versiones se prueban y documentan por separado. |
| Entorno virtual, Ruff y Pytest | Configurados en la Fase 0 | Aíslan las dependencias de desarrollo y ofrecen comprobaciones repetibles antes de integrar cambios. |
| Almacenamiento en memoria | Propuesta para la Fase 2 | Facilita la primera iteración y las pruebas sin desplegar una base de datos. No define una solución de persistencia definitiva. |
| Framework gráfico | No elegido | Separar los servicios de la interfaz permite decidirlo cuando se conozcan las necesidades reales del adaptador. |
| Raíz de composición | Pendiente | Tendrá sentido cuando haya dependencias reales que conectar; no se añade un punto de entrada provisional. |
| Repositorio privado, ramas y PR | Flujo acordado para esta fase | Permite colaborar sin publicar material académico y deja un registro revisable sin imponer revisores obligatorios. |

Las decisiones que afecten a arquitectura o alcance necesitan acuerdo del equipo. Las ambigüedades funcionales se contrastan con Marcos antes de implementar. Los criterios de partida están en el [registro de requisitos](../../FEATURES.md), no en prototipos ni en ejemplos de esta documentación.
