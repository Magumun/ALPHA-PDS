import unittest

from adaptadores.persistencia.memoria import (
    RepositorioAeronavesEnMemoria,
    RepositorioIncidenciasEnMemoria,
    RepositorioMisionesEnMemoria,
    RepositorioPilotosEnMemoria,
)
from aplicacion.actor import Actor
from aplicacion.servicio_aeronaves import ServicioAeronaves
from aplicacion.servicio_incidencias import ServicioIncidencias
from aplicacion.servicio_misiones import ServicioMisiones
from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.incidencia import ClasificacionIncidencia, EstadoIncidencia, Incidencia
from dominio.piloto import Alumno


class TestServicioIncidencias(unittest.TestCase):
    """RF-09 a RF-11, RF-14 y efecto sobre RF-07."""

    def setUp(self):
        self.aeronaves = RepositorioAeronavesEnMemoria()
        self.incidencias = RepositorioIncidenciasEnMemoria()
        self.servicio = ServicioIncidencias(self.incidencias, self.aeronaves)
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)
        self.aeronaves.guardar(self.aeronave)

    def registrar_bloqueante(self):
        return self.servicio.registrar(
            Actor.OPERACIONES,
            self.aeronave.matricula,
            EstadoIncidencia.ABIERTA,
            ClasificacionIncidencia.BLOQUEANTE,
        )

    def test_registrar_bloqueante_afecta_a_la_aeronave_y_a_la_asignacion(self):
        incidencia = self.registrar_bloqueante()
        self.assertIs(incidencia.aeronave, self.aeronave)
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)
        self.assertEqual(self.incidencias.listar(), [incidencia])

        pilotos = RepositorioPilotosEnMemoria()
        pilotos.guardar(Alumno("A-01", "Alicia", "Teniente"))
        misiones = RepositorioMisionesEnMemoria()
        servicio_misiones = ServicioMisiones(misiones, pilotos, self.aeronaves)
        with self.assertRaises(ValueError):
            servicio_misiones.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-01")
        self.assertEqual(misiones.listar(), [])

    def test_registrar_no_bloqueante_o_cerrada_conserva_el_estado_de_aeronave(self):
        for estado, clasificacion in (
            (EstadoIncidencia.ABIERTA, ClasificacionIncidencia.NO_BLOQUEANTE),
            (EstadoIncidencia.CERRADA, None),
        ):
            with self.subTest(estado=estado):
                self.servicio.registrar(Actor.MANTENIMIENTO, "PDS-01", estado, clasificacion)
                self.assertIs(self.aeronave.estado, EstadoAeronave.DISPONIBLE)
        self.aeronave.marcar_no_disponible()
        self.servicio.registrar(Actor.MANTENIMIENTO, "PDS-01", EstadoIncidencia.CERRADA)
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_reclasificar_como_bloqueante_bloquea_y_reclasificar_de_vuelta_no_recupera(self):
        incidencia = self.servicio.registrar(
            Actor.MANTENIMIENTO,
            "PDS-01",
            EstadoIncidencia.ABIERTA,
            ClasificacionIncidencia.NO_BLOQUEANTE,
        )
        self.servicio.modificar(
            Actor.OPERACIONES, incidencia, clasificacion=ClasificacionIncidencia.BLOQUEANTE
        )
        self.assertTrue(incidencia.es_bloqueante_abierta())
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

        self.servicio.modificar(
            Actor.MANTENIMIENTO, incidencia, clasificacion=ClasificacionIncidencia.NO_BLOQUEANTE
        )
        self.assertFalse(incidencia.es_bloqueante_abierta())
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_reabrir_como_bloqueante_aplica_el_bloqueo(self):
        incidencia = self.servicio.registrar(
            Actor.OPERACIONES, "PDS-01", EstadoIncidencia.CERRADA
        )
        self.servicio.modificar(
            Actor.MANTENIMIENTO,
            incidencia,
            estado=EstadoIncidencia.ABIERTA,
            clasificacion=ClasificacionIncidencia.BLOQUEANTE,
        )
        self.assertTrue(incidencia.es_bloqueante_abierta())
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_autorizacion_explicita_requiere_resolver_todos_los_bloqueos(self):
        primera = self.registrar_bloqueante()
        segunda = self.registrar_bloqueante()
        self.servicio.modificar(Actor.OPERACIONES, primera, estado=EstadoIncidencia.CERRADA)
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)
        with self.assertRaises(ValueError):
            self.servicio.autorizar_disponibilidad(Actor.MANTENIMIENTO, "PDS-01")

        self.servicio.modificar(Actor.MANTENIMIENTO, segunda, estado=EstadoIncidencia.CERRADA)
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)
        self.servicio.autorizar_disponibilidad(Actor.MANTENIMIENTO, "PDS-01")
        self.assertIs(self.aeronave.estado, EstadoAeronave.DISPONIBLE)

    def test_autorizacion_no_disponible_admite_una_incidencia_abierta_no_bloqueante(self):
        incidencia = self.registrar_bloqueante()
        self.servicio.modificar(
            Actor.MANTENIMIENTO, incidencia, clasificacion=ClasificacionIncidencia.NO_BLOQUEANTE
        )
        self.servicio.autorizar_disponibilidad(Actor.MANTENIMIENTO, "PDS-01")
        self.assertIs(self.aeronave.estado, EstadoAeronave.DISPONIBLE)
        self.assertIs(incidencia.estado, EstadoIncidencia.ABIERTA)

    def test_autorizacion_rechaza_aeronaves_fuera_del_estado_acordado(self):
        for estado in (EstadoAeronave.DISPONIBLE, EstadoAeronave.EN_MANTENIMIENTO):
            aeronave = Aeronave("PDS-02", "Modelo", estado)
            self.aeronaves.guardar(aeronave)
            with self.subTest(estado=estado), self.assertRaises(ValueError):
                self.servicio.autorizar_disponibilidad(Actor.MANTENIMIENTO, "PDS-02")
            self.assertIs(aeronave.estado, estado)
        with self.assertRaises(LookupError):
            self.servicio.autorizar_disponibilidad(Actor.MANTENIMIENTO, "PDS-99")

    def test_mantenimiento_puede_autorizar_segun_el_criterio_acordado(self):
        aeronave = Aeronave("PDS-02", "Modelo", EstadoAeronave.NO_DISPONIBLE)
        self.aeronaves.guardar(aeronave)
        self.servicio.autorizar_disponibilidad(Actor.MANTENIMIENTO, "PDS-02")
        self.assertIs(aeronave.estado, EstadoAeronave.DISPONIBLE)

    def test_permisos_de_registro_modificacion_consulta_y_autorizacion(self):
        with self.assertRaises(PermissionError):
            self.servicio.registrar(Actor.PILOTO, "PDS-01", EstadoIncidencia.CERRADA)
        incidencia = self.registrar_bloqueante()
        with self.assertRaises(PermissionError):
            self.servicio.modificar(Actor.PILOTO, incidencia, estado=EstadoIncidencia.CERRADA)
        self.assertTrue(incidencia.es_bloqueante_abierta())

        with self.assertRaises(PermissionError):
            self.servicio.consultar(Actor.PILOTO)
        self.assertEqual(self.servicio.consultar(Actor.OPERACIONES), [incidencia])
        self.assertEqual(self.servicio.consultar(Actor.MANTENIMIENTO), [incidencia])

        self.servicio.modificar(Actor.OPERACIONES, incidencia, estado=EstadoIncidencia.CERRADA)
        for actor in (Actor.OPERACIONES, Actor.PILOTO):
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                self.servicio.autorizar_disponibilidad(actor, "PDS-01")
        self.assertIs(self.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_rechaza_registros_y_modificaciones_invalidos_sin_mutar_datos(self):
        with self.assertRaises(LookupError):
            self.servicio.registrar(Actor.OPERACIONES, "PDS-99", EstadoIncidencia.CERRADA)
        with self.assertRaises(ValueError):
            self.servicio.registrar(Actor.OPERACIONES, "PDS-01", EstadoIncidencia.ABIERTA)
        sin_registrar = Incidencia(self.aeronave, EstadoIncidencia.CERRADA)
        with self.assertRaises(LookupError):
            self.servicio.modificar(Actor.OPERACIONES, sin_registrar)
        self.assertEqual(self.incidencias.listar(), [])

        cerrada = self.servicio.registrar(Actor.OPERACIONES, "PDS-01", EstadoIncidencia.CERRADA)
        with self.assertRaises(ValueError):
            self.servicio.modificar(Actor.OPERACIONES, cerrada, estado=EstadoIncidencia.ABIERTA)
        self.assertIs(cerrada.estado, EstadoIncidencia.CERRADA)
        self.assertIsNone(cerrada.clasificacion)
        self.assertIs(self.aeronave.estado, EstadoAeronave.DISPONIBLE)

    def test_modificar_una_incidencia_no_reincorpora_su_aeronave_retirada(self):
        incidencia = self.servicio.registrar(
            Actor.OPERACIONES, "PDS-01", EstadoIncidencia.CERRADA
        )
        ServicioAeronaves(self.aeronaves).eliminar(Actor.OPERACIONES, "PDS-01")
        self.servicio.modificar(
            Actor.MANTENIMIENTO,
            incidencia,
            estado=EstadoIncidencia.ABIERTA,
            clasificacion=ClasificacionIncidencia.BLOQUEANTE,
        )
        self.assertIs(incidencia.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)
        self.assertIsNone(self.aeronaves.buscar_por_matricula("PDS-01"))
