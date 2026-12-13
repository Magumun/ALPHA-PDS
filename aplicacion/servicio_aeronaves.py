from dominio.aeronave import Aeronave
from puertos.repositorio_aeronaves import RepositorioAeronaves

from .actor import Actor, exigir_permiso


class ServicioAeronaves:
    def __init__(self, aeronaves: RepositorioAeronaves) -> None:
        self._aeronaves = aeronaves

    def registrar(self, actor: Actor, aeronave: Aeronave) -> Aeronave:
        exigir_permiso(actor, Actor.OPERACIONES)
        if not isinstance(aeronave, Aeronave):
            raise TypeError("El registro requiere una Aeronave.")
        if self._aeronaves.buscar_por_matricula(aeronave.matricula) is not None:
            raise ValueError("Ya existe una aeronave con esa matrícula.")
        self._aeronaves.guardar(aeronave)
        return aeronave

    def eliminar(self, actor: Actor, matricula: str) -> bool:
        exigir_permiso(actor, Actor.OPERACIONES)
        return self._aeronaves.eliminar(matricula)

    def listar(self, actor: Actor) -> list[Aeronave]:
        exigir_permiso(actor, Actor.OPERACIONES, Actor.PILOTO)
        return self._aeronaves.listar()
