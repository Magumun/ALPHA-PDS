from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.incidencia import ClasificacionIncidencia, EstadoIncidencia, Incidencia
from puertos.repositorio_aeronaves import RepositorioAeronaves
from puertos.repositorio_incidencias import RepositorioIncidencias

from .actor import Actor, exigir_permiso


class ServicioIncidencias:
    def __init__(
        self, incidencias: RepositorioIncidencias, aeronaves: RepositorioAeronaves
    ) -> None:
        self._incidencias = incidencias
        self._aeronaves = aeronaves

    def registrar(
        self,
        actor: Actor,
        matricula: str,
        estado: EstadoIncidencia,
        clasificacion: ClasificacionIncidencia | None = None,
    ) -> Incidencia:
        exigir_permiso(actor, Actor.OPERACIONES, Actor.MANTENIMIENTO)
        incidencia = Incidencia(self._buscar_aeronave(matricula), estado, clasificacion)
        self._guardar_y_aplicar_bloqueo(incidencia)
        return incidencia

    def modificar(
        self,
        actor: Actor,
        incidencia: Incidencia,
        *,
        estado: EstadoIncidencia | None = None,
        clasificacion: ClasificacionIncidencia | None = None,
    ) -> None:
        exigir_permiso(actor, Actor.OPERACIONES, Actor.MANTENIMIENTO)
        if not any(registrada is incidencia for registrada in self._incidencias.listar()):
            raise LookupError("La incidencia no está registrada.")
        nuevo_estado = incidencia.estado if estado is None else estado
        if nuevo_estado is EstadoIncidencia.ABIERTA and clasificacion is None:
            clasificacion = incidencia.clasificacion
        incidencia.modificar(nuevo_estado, clasificacion)
        self._guardar_y_aplicar_bloqueo(incidencia)

    def consultar(self, actor: Actor) -> list[Incidencia]:
        exigir_permiso(actor, Actor.OPERACIONES, Actor.MANTENIMIENTO)
        return self._incidencias.listar()

    def opciones_aeronaves(self, actor: Actor) -> list[str]:
        """Devuelve las matrículas necesarias para seleccionar una aeronave."""
        exigir_permiso(actor, Actor.OPERACIONES, Actor.MANTENIMIENTO)
        return [aeronave.matricula for aeronave in self._aeronaves.listar()]

    def autorizar_disponibilidad(self, actor: Actor, matricula: str) -> None:
        exigir_permiso(actor, Actor.MANTENIMIENTO)
        aeronave = self._buscar_aeronave(matricula)
        if aeronave.estado is not EstadoAeronave.NO_DISPONIBLE:
            raise ValueError("La aeronave debe estar No disponible.")
        if any(
            incidencia.es_bloqueante_abierta()
            for incidencia in self._incidencias.listar_por_aeronave(aeronave)
        ):
            raise ValueError("La aeronave tiene incidencias abiertas bloqueantes.")
        aeronave.recuperar_disponibilidad()
        self._aeronaves.guardar(aeronave)

    def _buscar_aeronave(self, matricula: str) -> Aeronave:
        aeronave = self._aeronaves.buscar_por_matricula(matricula)
        if aeronave is None:
            raise LookupError("La aeronave no está registrada.")
        return aeronave

    def _guardar_y_aplicar_bloqueo(self, incidencia: Incidencia) -> None:
        self._incidencias.guardar(incidencia)
        if incidencia.es_bloqueante_abierta():
            aeronave = incidencia.aeronave
            aeronave.marcar_no_disponible()
            # La incidencia conserva su referencia aunque la aeronave se haya retirado.
            if self._aeronaves.buscar_por_matricula(aeronave.matricula) is aeronave:
                self._aeronaves.guardar(aeronave)
