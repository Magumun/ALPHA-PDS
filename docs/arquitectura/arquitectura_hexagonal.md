# Arquitectura hexagonal de ALPHA-PDS / SIGEA

La arquitectura separa las reglas del sistema de la interfaz gráfica y del almacenamiento. Facilita probar el dominio y los servicios de forma aislada, así como sustituir un adaptador sin reescribir el núcleo.

```mermaid
flowchart LR
    GUI["PySide6: adaptador de entrada"] --> APP["Servicios de aplicación"]
    APP --> DOM["Dominio"]
    APP --> P["Puertos ABC"]
    MEM["Adaptador de salida: memoria"] -->|implementa| P
    M["main.py: composición"] -.-> GUI
    M -.-> APP
    M -.-> MEM
```

| Capa | Rutas | Responsabilidad |
| --- | --- | --- |
| Dominio | `dominio/aeronave.py`, `piloto.py`, `mision.py`, `incidencia.py` | Entidades, especializaciones y reglas locales. |
| Aplicación | `aplicacion/actor.py`, `servicio_aeronaves.py`, `servicio_pilotos.py`, `servicio_misiones.py`, `servicio_incidencias.py` | Coordinar casos de uso, permisos y repositorios inyectados. |
| Puertos | `puertos/` | Cuatro contratos abstractos de repositorio, sin almacenamiento concreto. |
| Salida | `adaptadores/persistencia/memoria.py` | Almacenamiento temporal: aeronaves por matrícula, pilotos por ID, misiones e incidencias por referencia. |
| Entrada | `adaptadores/gui/` | PySide6, formularios, tablas, bienvenida, perfiles y estilos QSS. |
| Composición | `main.py` | Crear una instancia por repositorio, servicios y GUI; inyectar dependencias. |

Las dependencias apuntan al núcleo; los servicios no dependen de adaptadores concretos, y la GUI no accede directamente a repositorios. El cambio de perfil mantiene los objetos en la misma sesión. No hay autenticación ni base de datos persistente.

## Ejemplo: modificación de misión (RF-06)

La GUI envía los reemplazos a ServicioMisiones. El servicio comprueba el actor y que las entidades estén registradas. El dominio valida los tipos, la disponibilidad de una aeronave de sustitución y el instructor obligatorio cuando corresponda. La modificación se aplica únicamente cuando todos los reemplazos son válidos, manteniendo la modalidad. La selección usa la referencia de la misión, sin crear un ID interno.

## Verificación y distribución

Las pruebas se separan de la interfaz. Codex comunicó 63 pruebas de SIGEA superadas y 12 de infraestructura en el commit de integración; los recuentos acumulados figuran en [PLAN.md](../../PLAN.md). El ejecutable Windows se genera mediante PyInstaller siguiendo [COMPILACION.md](../../COMPILACION.md), sin modificar dominio ni servicios.
