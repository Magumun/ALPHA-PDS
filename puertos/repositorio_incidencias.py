from abc import ABC, abstractmethod

from dominio.aeronave import Aeronave
from dominio.incidencia import Incidencia


class RepositorioIncidencias(ABC):
    @abstractmethod
    def guardar(self, incidencia: Incidencia) -> None:
        """Guarda la incidencia y actualiza la entrada al guardar de nuevo la misma instancia."""

    @abstractmethod
    def listar(self) -> list[Incidencia]:
        """Devuelve las referencias a las incidencias registradas."""

    @abstractmethod
    def listar_por_aeronave(self, aeronave: Aeronave) -> list[Incidencia]:
        """Devuelve las incidencias asociadas a la aeronave en cualquier estado."""
