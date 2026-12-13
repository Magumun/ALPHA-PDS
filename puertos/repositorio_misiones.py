from abc import ABC, abstractmethod

from dominio.mision import Mision


class RepositorioMisiones(ABC):
    @abstractmethod
    def guardar(self, mision: Mision) -> None:
        """Guarda la misión y actualiza la entrada si se vuelve a guardar la misma instancia."""

    @abstractmethod
    def listar(self) -> list[Mision]:
        """Devuelve las referencias a las misiones registradas."""
