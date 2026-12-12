from dominio.aeronave import Aeronave
from dominio.incidencia import Incidencia
from dominio.mision import Mision
from dominio.piloto import Piloto
from puertos.repositorio_aeronaves import RepositorioAeronaves
from puertos.repositorio_incidencias import RepositorioIncidencias
from puertos.repositorio_misiones import RepositorioMisiones
from puertos.repositorio_pilotos import RepositorioPilotos


class RepositorioAeronavesEnMemoria(RepositorioAeronaves):
    def __init__(self) -> None:
        self._aeronaves: dict[str, Aeronave] = {}

    def guardar(self, aeronave: Aeronave) -> None:
        self._aeronaves[aeronave.matricula] = aeronave

    def buscar_por_matricula(self, matricula: str) -> Aeronave | None:
        return self._aeronaves.get(matricula)

    def eliminar(self, matricula: str) -> bool:
        return self._aeronaves.pop(matricula, None) is not None

    def listar(self) -> list[Aeronave]:
        return list(self._aeronaves.values())


class RepositorioPilotosEnMemoria(RepositorioPilotos):
    def __init__(self) -> None:
        self._pilotos: dict[str, Piloto] = {}

    def guardar(self, piloto: Piloto) -> None:
        self._pilotos[piloto.id] = piloto

    def buscar_por_id(self, id_piloto: str) -> Piloto | None:
        return self._pilotos.get(id_piloto)

    def eliminar(self, id_piloto: str) -> bool:
        return self._pilotos.pop(id_piloto, None) is not None

    def listar(self) -> list[Piloto]:
        return list(self._pilotos.values())


class RepositorioMisionesEnMemoria(RepositorioMisiones):
    def __init__(self) -> None:
        self._misiones: list[Mision] = []

    def guardar(self, mision: Mision) -> None:
        if not any(registrada is mision for registrada in self._misiones):
            self._misiones.append(mision)

    def listar(self) -> list[Mision]:
        return self._misiones.copy()


class RepositorioIncidenciasEnMemoria(RepositorioIncidencias):
    def __init__(self) -> None:
        self._incidencias: list[Incidencia] = []

    def guardar(self, incidencia: Incidencia) -> None:
        if not any(registrada is incidencia for registrada in self._incidencias):
            self._incidencias.append(incidencia)

    def listar(self) -> list[Incidencia]:
        return self._incidencias.copy()

    def listar_por_aeronave(self, aeronave: Aeronave) -> list[Incidencia]:
        return [
            incidencia
            for incidencia in self._incidencias
            if incidencia.aeronave is aeronave
        ]
