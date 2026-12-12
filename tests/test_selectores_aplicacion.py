import unittest

from adaptadores.persistencia.memoria import (
    RepositorioAeronavesEnMemoria,
    RepositorioIncidenciasEnMemoria,
    RepositorioMisionesEnMemoria,
    RepositorioPilotosEnMemoria,
)
from aplicacion.actor import Actor
from aplicacion.servicio_incidencias import ServicioIncidencias
from aplicacion.servicio_misiones import ServicioMisiones
from aplicacion.servicio_pilotos import ServicioPilotos
from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.piloto import Alumno, Instructor


class TestSelectoresAplicacion(unittest.TestCase):
    def setUp(self):
        self.aeronaves = RepositorioAeronavesEnMemoria()
        self.aeronaves.guardar(Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE))
        self.pilotos = RepositorioPilotosEnMemoria()
        self.pilotos.guardar(Alumno("A-SENSIBLE", "Alicia", "Teniente"))
        self.pilotos.guardar(Instructor("I-SENSIBLE", "Bruno", "Capitán"))

    def test_opciones_de_pilotos_reservadas_a_operaciones_y_con_etiquetas_sin_id(self):
        servicio = ServicioPilotos(self.pilotos)
        opciones = servicio.opciones_para_operaciones(Actor.OPERACIONES)
        self.assertEqual(
            opciones,
            [
                ("A-SENSIBLE", {"nombre": "Alicia", "rango": "Teniente", "tipo": "Alumno"}),
                ("I-SENSIBLE", {"nombre": "Bruno", "rango": "Capitán", "tipo": "Instructor"}),
            ],
        )
        self.assertEqual(servicio.listar(Actor.PILOTO), [datos for _, datos in opciones])
        for actor in (Actor.MANTENIMIENTO, Actor.PILOTO):
            with self.subTest(actor=actor), self.assertRaises(PermissionError):
                servicio.opciones_para_operaciones(actor)

    def test_opciones_de_misiones_conservan_la_referencia_y_los_permisos_de_rf12(self):
        servicio = ServicioMisiones(
            RepositorioMisionesEnMemoria(), self.pilotos, self.aeronaves
        )
        mision = servicio.crear_supervisada(
            Actor.OPERACIONES, "A-SENSIBLE", "PDS-01", "I-SENSIBLE"
        )
        for actor in (Actor.OPERACIONES, Actor.PILOTO):
            with self.subTest(actor=actor):
                (referencia, datos), = servicio.opciones(actor)
                self.assertIs(referencia, mision)
                self.assertEqual(datos, servicio.consultar(actor, mision))
                self.assertNotIn("A-SENSIBLE", datos.values())
                self.assertNotIn("I-SENSIBLE", datos.values())
        with self.assertRaises(PermissionError):
            servicio.opciones(Actor.MANTENIMIENTO)

    def test_opciones_de_incidencias_solo_exponen_matriculas_a_los_responsables(self):
        servicio = ServicioIncidencias(RepositorioIncidenciasEnMemoria(), self.aeronaves)
        for actor in (Actor.OPERACIONES, Actor.MANTENIMIENTO):
            with self.subTest(actor=actor):
                self.assertEqual(servicio.opciones_aeronaves(actor), ["PDS-01"])
        with self.assertRaises(PermissionError):
            servicio.opciones_aeronaves(Actor.PILOTO)
