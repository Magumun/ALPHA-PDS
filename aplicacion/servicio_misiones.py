from dominio.aeronave import Aeronave
from dominio.mision import EntrenamientoAutonomo, EntrenamientoSupervisado, Mision
from dominio.piloto import Alumno, Instructor
from puertos.repositorio_aeronaves import RepositorioAeronaves
from puertos.repositorio_misiones import RepositorioMisiones
from puertos.repositorio_pilotos import RepositorioPilotos

from .actor import Actor, exigir_permiso


class ServicioMisiones:
    def __init__(
        self,
        misiones: RepositorioMisiones,
        pilotos: RepositorioPilotos,
        aeronaves: RepositorioAeronaves,
    ) -> None:
        self._misiones = misiones
        self._pilotos = pilotos
        self._aeronaves = aeronaves

    def crear_autonoma(
        self, actor: Actor, id_alumno: str, matricula: str
    ) -> EntrenamientoAutonomo:
        exigir_permiso(actor, Actor.OPERACIONES)
        mision = EntrenamientoAutonomo(
            self._buscar_alumno(id_alumno), self._buscar_aeronave(matricula)
        )
        self._misiones.guardar(mision)
        return mision

    def crear_supervisada(
        self, actor: Actor, id_alumno: str, matricula: str, id_instructor: str
    ) -> EntrenamientoSupervisado:
        exigir_permiso(actor, Actor.OPERACIONES)
        mision = EntrenamientoSupervisado(
            self._buscar_alumno(id_alumno),
            self._buscar_aeronave(matricula),
            self._buscar_instructor(id_instructor),
        )
        self._misiones.guardar(mision)
        return mision

    def modificar(
        self,
        actor: Actor,
        mision: Mision,
        *,
        id_alumno: str | None = None,
        matricula: str | None = None,
        id_instructor: str | None = None,
    ) -> None:
        exigir_permiso(actor, Actor.OPERACIONES)
        self._comprobar_registro(mision)
        alumno = self._buscar_alumno(id_alumno) if id_alumno is not None else None
        aeronave = self._buscar_aeronave(matricula) if matricula is not None else None

        if isinstance(mision, EntrenamientoSupervisado):
            instructor = (
                self._buscar_instructor(id_instructor) if id_instructor is not None else None
            )
            mision.modificar(alumno=alumno, aeronave=aeronave, instructor=instructor)
        else:
            if id_instructor is not None:
                raise ValueError("El entrenamiento autónomo no admite un instructor.")
            mision.modificar(alumno=alumno, aeronave=aeronave)
        self._misiones.guardar(mision)

    def consultar(self, actor: Actor, mision: Mision) -> dict[str, str]:
        exigir_permiso(actor, Actor.OPERACIONES, Actor.PILOTO)
        self._comprobar_registro(mision)
        return self._datos_visibles(mision)

    def opciones(self, actor: Actor) -> list[tuple[Mision, dict[str, str]]]:
        """Devuelve misiones seleccionables con la misma vista de la consulta."""
        exigir_permiso(actor, Actor.OPERACIONES, Actor.PILOTO)
        return [(mision, self._datos_visibles(mision)) for mision in self._misiones.listar()]

    @staticmethod
    def _datos_visibles(mision: Mision) -> dict[str, str]:
        aeronave = mision.aeronave
        datos = {
            "tipo": "Autónomo",
            "nombre_alumno": mision.alumno.nombre,
            "rango_alumno": mision.alumno.rango,
            "matricula": aeronave.matricula,
            "modelo": aeronave.modelo,
            "estado_aeronave": aeronave.estado.value,
        }
        if isinstance(mision, EntrenamientoSupervisado):
            datos["tipo"] = "Supervisado"
            datos["nombre_instructor"] = mision.instructor.nombre
            datos["rango_instructor"] = mision.instructor.rango
        return datos

    def _comprobar_registro(self, mision: Mision) -> None:
        if not any(registrada is mision for registrada in self._misiones.listar()):
            raise LookupError("La misión no está registrada.")

    def _buscar_aeronave(self, matricula: str) -> Aeronave:
        aeronave = self._aeronaves.buscar_por_matricula(matricula)
        if aeronave is None:
            raise LookupError("La aeronave no está registrada.")
        return aeronave

    def _buscar_alumno(self, id_alumno: str) -> Alumno:
        alumno = self._pilotos.buscar_por_id(id_alumno)
        if alumno is None:
            raise LookupError("El alumno no está registrado.")
        if not isinstance(alumno, Alumno):
            raise TypeError("La misión requiere un Alumno.")
        return alumno

    def _buscar_instructor(self, id_instructor: str) -> Instructor:
        instructor = self._pilotos.buscar_por_id(id_instructor)
        if instructor is None:
            raise LookupError("El instructor no está registrado.")
        if not isinstance(instructor, Instructor):
            raise TypeError("El entrenamiento supervisado requiere un Instructor.")
        return instructor
