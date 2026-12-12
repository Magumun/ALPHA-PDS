# Flujo colaborativo

Una Issue delimita el trabajo; una rama separa los cambios; una Pull Request permite comprobarlos antes de integrarlos. La separación reduce el riesgo de que dos cambios afecten a `main` al mismo tiempo y deja un rastro útil para el informe del profesor.

| Paso | Acuerdo del equipo |
| --- | --- |
| Elegir trabajo | Revisar el estado y las dependencias de la Issue. Acordar quién la aborda; evitar duplicados. |
| Empezar | Actualizar `main` y crear una rama corta para un cambio concreto. |
| Coordinar | Avisar si se comparten archivos o contratos. Repartir el trabajo por capas, no por líneas del mismo archivo. |
| Revisar | Leer el diff, ejecutar las comprobaciones y mencionar los límites en la Pull Request. La revisión de otro compañero es recomendable, no obligatoria. |
| Integrar | Quien tenga escritura puede integrar su propia PR si el cambio está listo. No forzar una fusión si hay fallos o conflictos. |
| Cerrar | Confirmar que el cambio aparece en `main` y actualizar Issue, PLAN o trazabilidad según corresponda. |

No se ha establecido a Manuel como revisor obligatorio. No hay que pedirle que fusione cada cambio. Para preparar los comandos y resolver conflictos, consulta [CONTRIBUTING](../../CONTRIBUTING.md); para actualizar el estado de una tarea, consulta la [metodología](../metodologia/metodologia.md).
