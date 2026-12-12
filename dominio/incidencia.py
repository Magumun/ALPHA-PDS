from enum import Enum

from .aeronave import Aeronave


class EstadoIncidencia(Enum):
    ABIERTA = "Abierta"
    CERRADA = "Cerrada"


class ClasificacionIncidencia(Enum):
    BLOQUEANTE = "Bloqueante"
    NO_BLOQUEANTE = "No bloqueante"


class Incidencia:
    def __init__(
        self,
        aeronave: Aeronave,
        estado: EstadoIncidencia,
        clasificacion: ClasificacionIncidencia | None = None,
    ) -> None:
        if not isinstance(aeronave, Aeronave):
            raise TypeError("La incidencia requiere una Aeronave.")
        self._aeronave = aeronave
        self.modificar(estado, clasificacion)

    @property
    def aeronave(self) -> Aeronave:
        return self._aeronave

    @property
    def estado(self) -> EstadoIncidencia:
        return self._estado

    @property
    def clasificacion(self) -> ClasificacionIncidencia | None:
        return self._clasificacion

    def modificar(
        self,
        estado: EstadoIncidencia,
        clasificacion: ClasificacionIncidencia | None = None,
    ) -> None:
        if not isinstance(estado, EstadoIncidencia):
            raise TypeError("El estado debe ser un EstadoIncidencia.")
        if clasificacion is not None and not isinstance(
            clasificacion, ClasificacionIncidencia
        ):
            raise TypeError("La clasificación debe ser una ClasificacionIncidencia.")
        if estado is EstadoIncidencia.ABIERTA and clasificacion is None:
            raise ValueError("Una incidencia abierta requiere una clasificación.")

        self._estado = estado
        self._clasificacion = clasificacion if estado is EstadoIncidencia.ABIERTA else None

    def es_bloqueante_abierta(self) -> bool:
        return (
            self._estado is EstadoIncidencia.ABIERTA
            and self._clasificacion is ClasificacionIncidencia.BLOQUEANTE
        )
