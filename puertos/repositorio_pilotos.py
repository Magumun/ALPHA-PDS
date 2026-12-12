from abc import ABC, abstractmethod

from dominio.piloto import Piloto


class RepositorioPilotos(ABC):
    @abstractmethod
    def guardar(self, piloto: Piloto) -> None:
        """Guarda el alumno o instructor usando su ID como clave."""

    @abstractmethod
    def buscar_por_id(self, id_piloto: str) -> Piloto | None:
        """Devuelve el piloto registrado o None si no existe."""

    @abstractmethod
    def eliminar(self, id_piloto: str) -> bool:
        """Retira el piloto del registro e indica si existía."""

    @abstractmethod
    def listar(self) -> list[Piloto]:
        """Devuelve los pilotos registrados."""
