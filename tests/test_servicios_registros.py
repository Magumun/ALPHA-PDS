import unittest

from adaptadores.persistencia.memoria import (
    RepositorioAeronavesEnMemoria,
    RepositorioPilotosEnMemoria,
)
from aplicacion.actor import Actor
from aplicacion.servicio_aeronaves import ServicioAeronaves
from aplicacion.servicio_pilotos import ServicioPilotos
from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.piloto import Alumno, Instructor, Piloto


class TestServicioAeronaves(unittest.TestCase):
    """RF-01, RF-02 y RF-13."""

    def setUp(self):
        self.repositorio = RepositorioAeronavesEnMemoria()
        self.servicio = ServicioAeronaves(self.repositorio)
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.EN_MANTENIMIENTO)

    def test_operaciones_registra_y_retira_aeronaves(self):
        self.servicio.registrar(Actor.OPERACIONES, self.aeronave)
        self.assertIs(self.repositorio.buscar_por_matricula("PDS-01"), self.aeronave)
        self.assertTrue(self.servicio.eliminar(Actor.OPERACIONES, "PDS-01"))
        self.assertFalse(self.servicio.eliminar(Actor.OPERACIONES, "PDS-01"))
        self.assertEqual(self.repositorio.listar(), [])

    def test_alta_duplicada_conserva_la_aeronave_y_su_estado(self):
        self.servicio.registrar(Actor.OPERACIONES, self.aeronave)
        duplicada = Aeronave("PDS-01", "Otro modelo", EstadoAeronave.DISPONIBLE)
        with self.assertRaises(ValueError):
            self.servicio.registrar(Actor.OPERACIONES, duplicada)
        (registrada,) = self.repositorio.listar()
        self.assertIs(registrada, self.aeronave)
        self.assertIs(registrada.estado, EstadoAeronave.EN_MANTENIMIENTO)

    def test_permisos_de_registro_baja_y_listado(self):
        for actor in (Actor.MANTENIMIENTO, Actor.PILOTO):
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                self.servicio.registrar(actor, self.aeronave)
        self.assertEqual(self.repositorio.listar(), [])

        self.servicio.registrar(Actor.OPERACIONES, self.aeronave)
        for actor in (Actor.MANTENIMIENTO, Actor.PILOTO):
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                self.servicio.eliminar(actor, self.aeronave.matricula)
        for actor in (Actor.OPERACIONES, Actor.PILOTO):
            with self.subTest(actor=actor):
                self.assertEqual(self.servicio.listar(actor), [self.aeronave])
        with self.assertRaises(PermissionError):
            self.servicio.listar(Actor.MANTENIMIENTO)


class TestServicioPilotos(unittest.TestCase):
    """RF-03, RF-04 y RF-13."""

    def setUp(self):
        self.repositorio = RepositorioPilotosEnMemoria()
        self.servicio = ServicioPilotos(self.repositorio)
        self.alumno = Alumno("A-01", "Alicia", "Teniente")
        self.instructor = Instructor("I-01", "Bruno", "Capitán")

    def test_operaciones_registra_ambos_tipos_y_retira_un_piloto(self):
        self.servicio.registrar(Actor.OPERACIONES, self.alumno)
        self.servicio.registrar(Actor.OPERACIONES, self.instructor)
        self.assertIs(self.repositorio.buscar_por_id("A-01"), self.alumno)
        self.assertIs(self.repositorio.buscar_por_id("I-01"), self.instructor)
        self.assertTrue(self.servicio.eliminar(Actor.OPERACIONES, "A-01"))
        self.assertFalse(self.servicio.eliminar(Actor.OPERACIONES, "A-01"))
        self.assertEqual(self.repositorio.listar(), [self.instructor])

    def test_rechaza_piloto_generico_e_id_duplicado(self):
        with self.assertRaises(TypeError):
            self.servicio.registrar(Actor.OPERACIONES, Piloto("P-01", "Clara", "Teniente"))
        self.servicio.registrar(Actor.OPERACIONES, self.alumno)
        with self.assertRaises(ValueError):
            self.servicio.registrar(Actor.OPERACIONES, Instructor("A-01", "Bruno", "Capitán"))
        self.assertEqual(self.repositorio.listar(), [self.alumno])

    def test_permisos_y_listados_sin_id_sensible(self):
        for actor in (Actor.MANTENIMIENTO, Actor.PILOTO):
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                self.servicio.registrar(actor, self.alumno)
        self.assertEqual(self.repositorio.listar(), [])

        self.servicio.registrar(Actor.OPERACIONES, self.alumno)
        self.servicio.registrar(Actor.OPERACIONES, self.instructor)
        for actor in (Actor.MANTENIMIENTO, Actor.PILOTO):
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                self.servicio.eliminar(actor, self.alumno.id)
        for actor in (Actor.OPERACIONES, Actor.PILOTO):
            with self.subTest(actor=actor):
                self.assertEqual(
                    self.servicio.listar(actor),
                    [
                        {"nombre": "Alicia", "rango": "Teniente", "tipo": "Alumno"},
                        {"nombre": "Bruno", "rango": "Capitán", "tipo": "Instructor"},
                    ],
                )
        with self.assertRaises(PermissionError):
            self.servicio.listar(Actor.MANTENIMIENTO)
