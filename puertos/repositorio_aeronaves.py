from abc import ABC, abstractmethod

from dominio.aeronave import Aeronave


class RepositorioAeronaves(ABC):
    @abstractmethod
    def guardar(self, aeronave: Aeronave) -> None:
        """Guarda la aeronave usando su matrícula como clave."""

    @abstractmethod
    def buscar_por_matricula(self, matricula: str) -> Aeronave | None:
        """Devuelve la aeronave registrada o None si no existe."""

    @abstractmethod
    def eliminar(self, matricula: str) -> bool:
        """Retira la aeronave del registro e indica si existía."""

    @abstractmethod
    def listar(self) -> list[Aeronave]:
        """Devuelve las aeronaves registradas."""
