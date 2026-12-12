from dominio.piloto import Alumno, Instructor, Piloto
from puertos.repositorio_pilotos import RepositorioPilotos

from .actor import Actor, exigir_permiso


class ServicioPilotos:
    def __init__(self, pilotos: RepositorioPilotos) -> None:
        self._pilotos = pilotos

    def registrar(self, actor: Actor, piloto: Piloto) -> Piloto:
        exigir_permiso(actor, Actor.OPERACIONES)
        if not isinstance(piloto, (Alumno, Instructor)):
            raise TypeError("El registro requiere un Alumno o un Instructor.")
        if self._pilotos.buscar_por_id(piloto.id) is not None:
            raise ValueError("Ya existe un piloto con ese ID.")
        self._pilotos.guardar(piloto)
        return piloto

    def eliminar(self, actor: Actor, id_piloto: str) -> bool:
        exigir_permiso(actor, Actor.OPERACIONES)
        return self._pilotos.eliminar(id_piloto)

    def listar(self, actor: Actor) -> list[dict[str, str]]:
        exigir_permiso(actor, Actor.OPERACIONES, Actor.PILOTO)
        return [self._datos_visibles(piloto) for piloto in self._pilotos.listar()]

    def opciones_para_operaciones(self, actor: Actor) -> list[tuple[str, dict[str, str]]]:
        """Entrega la clave de selección y los datos que la interfaz puede mostrar."""
        exigir_permiso(actor, Actor.OPERACIONES)
        return [
            (piloto.id, self._datos_visibles(piloto)) for piloto in self._pilotos.listar()
        ]

    @staticmethod
    def _datos_visibles(piloto: Piloto) -> dict[str, str]:
        return {
            "nombre": piloto.nombre,
            "rango": piloto.rango,
            "tipo": "Alumno" if isinstance(piloto, Alumno) else "Instructor",
        }
