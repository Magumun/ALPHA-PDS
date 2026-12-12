# Arquitectura hexagonal de ALPHA-PDS

La decisión confirmada es separar las reglas del sistema de la interfaz y del almacenamiento. Con ello se pueden desarrollar y probar las reglas de manera aislada y cambiar la forma de entrada o de persistencia sin reescribir el dominio. En la Fase 0 existen los paquetes, no las clases, servicios ni adaptadores que se describen a continuación.

## Dirección de las dependencias

```mermaid
flowchart LR
    U["Actores confirmados"] --> E["Adaptador de entrada: GUI"]
    E --> A["Aplicación: servicios de casos de uso"]
    A --> D["Dominio: entidades e invariantes"]
    A --> P["Puertos: contratos abstractos de repositorio"]
    S["Adaptadores de salida"] -->|implementan| P
    C["Composición futura: main.py"] -.-> E
    C -.-> A
    C -.-> S
```

Las flechas sólidas entre paquetes representan dependencias. Los servicios reciben repositorios inyectados según sus contratos. La GUI llama a los servicios y no contiene reglas de negocio. La persistencia implementa los puertos. El dominio no depende de la GUI, de la persistencia ni de los servicios. `main.py` será la raíz de composición cuando exista una aplicación real: construirá dependencias y las inyectará, sin concentrar lógica funcional.

## Módulos previstos, no implementados

| Capa | Rutas orientativas | Responsabilidad |
| --- | --- | --- |
| Dominio | `dominio/aeronave.py`, `dominio/piloto.py`, `dominio/mision.py`, `dominio/incidencia.py` | Entidades y reglas. Las especializaciones de piloto y misión preservan el modelado confirmado. |
| Aplicación | `aplicacion/aeronaves.py`, `aplicacion/pilotos.py`, `aplicacion/misiones.py`, `aplicacion/incidencias.py` | Validar y coordinar las operaciones confirmadas con repositorios inyectados; no decidir presentación ni almacenamiento. |
| Puertos | Dentro de `puertos/`, contratos de repositorio según las operaciones confirmadas | Expresar las operaciones de persistencia que necesita la aplicación; no fijar una tecnología ni inventar identificadores. |
| Entrada | Dentro de `adaptadores/gui/`, módulos por concretar | Adaptar la interacción de los actores a las llamadas a servicios; no introducir autenticación. |
| Salida | Dentro de `adaptadores/persistencia/`, implementación en memoria propuesta | Implementar los contratos de los repositorios sin introducir una base de datos en esta fase. |
| Composición | `main.py` futuro | Conectar adaptadores y servicios en un único punto de entrada, cuando exista. |

Ejemplo de diseño, no implementación: si se modifica una misión, la GUI pasará la petición a un servicio. Este consultará las referencias necesarias mediante los puertos; las reglas de dominio impedirán cambiar la modalidad y la modificación no se aplicará si alguna asignación es inválida. La forma de identificar la misión para consultarla o editarla queda pendiente de aclaración, sin introducir identificadores internos.

La [especificación vinculante](../requisitos/reglas_funcionales.md) delimita estas capas. Consulta las [decisiones técnicas](decisiones_tecnicas.md) para distinguir decisiones de propuestas, y el [plan de pruebas](../pruebas/plan_pruebas.md) para el enfoque por capas.
