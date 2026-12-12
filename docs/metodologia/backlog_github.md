# Seguimiento técnico en GitHub

## Hito y etiquetas

El hito [Hito 2 - Metodología e implementación](https://github.com/Magumun/ALPHA-PDS/milestone/1) tiene fecha de **13 de diciembre de 2026**. Las [etiquetas](https://github.com/Magumun/ALPHA-PDS/labels) permiten filtrar por naturaleza, capa, prioridad e hito. La prioridad alta «propuesta» de RF-15 y RF-16 se conserva en sus fichas e Issues.

| Etiqueta | Color | Uso |
| --- | --- | --- |
| `funcionalidad` | `#1D76DB` | Requisito funcional o incremento aprobado. |
| `error` | `#D73A4A` | Defecto técnico o comportamiento incorrecto. |
| `documentacion` | `#0075CA` | Documentación, diagramas o material de entrega. |
| `pruebas` | `#0E8A16` | Pruebas, validación y evidencias. |
| `infraestructura` | `#5319E7` | Entorno, repositorio o integración continua. |
| `dominio` | `#FBCA04` | Entidades, invariantes y reglas de negocio. |
| `aplicacion` | `#B60205` | Servicios, casos de uso y coordinación. |
| `adaptadores` | `#006B75` | Entrada, salida y contratos de integración. |
| `prioridad-alta` | `#B60205` | Prioridad alta; consulta la especificación si es propuesta. |
| `prioridad-media` | `#FBCA04` | Prioridad media. |
| `prioridad-baja` | `#C2E0C6` | Prioridad baja para otras tareas; ningún RF inicial la utiliza. |
| `hito-2` | `#7057FF` | Seguimiento del Hito 2. |

## Definición de las 16 Issues

Se utiliza una Issue técnica sin asignar por cada identificador del [registro](../../FEATURES.md), cuyo título sigue el formato `[RF-XX] Nombre exacto`. Cada ficha contiene la descripción, los criterios, las dependencias, los módulos y el caso de prueba para reproducir su Issue. Las referencias concretas deben enlazar la ficha, las reglas y la matriz.

- **Implementación:** revisar el alcance y resolver dudas con Marcos; implementar únicamente en la fase y la capa acordadas; abrir una PR y actualizar la trazabilidad.
- **Pruebas:** preparar el caso CP correspondiente con datos ficticios; ejecutar las comprobaciones y registrar el resultado funcional real.
- **Clasificación:** `funcionalidad`, `hito-2`, prioridad y capa predominante. El número de cada Issue observado está en la [matriz](../requisitos/matriz_trazabilidad.md).

Antes de crear una Issue, busca el identificador entre las abiertas y cerradas, no solo en el tablero. Reutiliza la existente si corresponde al requisito. No asignes cuentas ni inventes responsables.

## Tablero

Las columnas y sus transiciones se definen en la [metodología](metodologia.md). Si ya existe un tablero equivalente, reutilízalo. Si no existe y GitHub Projects está disponible, utiliza un único tablero privado vinculado al repositorio, añade las Issues técnicas y mantenlas en Pendiente hasta que empiece su trabajo autorizado.

**Estado de la configuración:** GitHub muestra Projects habilitado en el repositorio. La sesión de GitHub CLI no tiene el permiso de lectura de Projects y no se pudo completar la comprobación desde el navegador. No se ha creado un tablero sin verificar si ya existe uno equivalente.

Desde una sesión autorizada, abre [Projects del repositorio](https://github.com/Magumun/ALPHA-PDS/projects). Si ya hay un tablero técnico equivalente, úsalo. En caso contrario, crea un proyecto privado en vista **Board**, vincúlalo a ALPHA-PDS y configura el campo de estado con las cuatro columnas acordadas. Añade las Issues existentes del hito, sin recrearlas ni asignarlas automáticamente.
