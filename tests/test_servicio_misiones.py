import unittest

from adaptadores.persistencia.memoria import (
    RepositorioAeronavesEnMemoria,
    RepositorioMisionesEnMemoria,
    RepositorioPilotosEnMemoria,
)
from aplicacion.actor import Actor
from aplicacion.servicio_aeronaves import ServicioAeronaves
from aplicacion.servicio_misiones import ServicioMisiones
from aplicacion.servicio_pilotos import ServicioPilotos
from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.mision import EntrenamientoAutonomo, EntrenamientoSupervisado
from dominio.piloto import Alumno, Instructor


class TestServicioMisiones(unittest.TestCase):
    """RF-02, RF-04 a RF-08, RF-12, RF-15 y RF-16."""

    def setUp(self):
        self.misiones = RepositorioMisionesEnMemoria()
        self.pilotos = RepositorioPilotosEnMemoria()
        self.aeronaves = RepositorioAeronavesEnMemoria()
        self.servicio = ServicioMisiones(self.misiones, self.pilotos, self.aeronaves)
        self.alumno = Alumno("A-01", "Alicia", "Teniente")
        self.instructor = Instructor("I-01", "Bruno", "Capitán")
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)
        self.pilotos.guardar(self.alumno)
        self.pilotos.guardar(self.instructor)
        self.aeronaves.guardar(self.aeronave)

    def test_crea_ambas_modalidades_con_referencias_registradas(self):
        autonoma = self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-01")
        supervisada = self.servicio.crear_supervisada(Actor.OPERACIONES, "A-01", "PDS-01", "I-01")
        self.assertIsInstance(autonoma, EntrenamientoAutonomo)
        self.assertIs(autonoma.alumno, self.alumno)
        self.assertIs(autonoma.aeronave, self.aeronave)
        self.assertIsInstance(supervisada, EntrenamientoSupervisado)
        self.assertIs(supervisada.instructor, self.instructor)
        self.assertEqual(self.misiones.listar(), [autonoma, supervisada])

    def test_rechaza_asignaciones_ausentes_o_de_tipo_incorrecto(self):
        for id_alumno, matricula, id_instructor, error in (
            ("A-99", "PDS-01", "I-01", LookupError),
            ("A-01", "PDS-99", "I-01", LookupError),
            ("A-01", "PDS-01", "I-99", LookupError),
            ("I-01", "PDS-01", "I-01", TypeError),
            ("A-01", "PDS-01", "A-01", TypeError),
        ):
            with self.subTest(
                id_alumno=id_alumno, matricula=matricula, id_instructor=id_instructor
            ):
                with self.assertRaises(error):
                    self.servicio.crear_supervisada(
                        Actor.OPERACIONES, id_alumno, matricula, id_instructor
                    )
        with self.assertRaises(TypeError):
            self.servicio.crear_supervisada(Actor.OPERACIONES, "A-01", "PDS-01")
        self.assertEqual(self.misiones.listar(), [])

    def test_rechaza_aeronaves_no_disponibles_y_en_mantenimiento(self):
        for estado in (EstadoAeronave.NO_DISPONIBLE, EstadoAeronave.EN_MANTENIMIENTO):
            self.aeronaves.guardar(Aeronave("PDS-02", "Modelo", estado))
            with self.subTest(estado=estado), self.assertRaises(ValueError):
                self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-02")
            with self.subTest(estado=estado), self.assertRaises(ValueError):
                self.servicio.crear_supervisada(Actor.OPERACIONES, "A-01", "PDS-02", "I-01")
        self.assertEqual(self.misiones.listar(), [])

    def test_bajas_bloquean_nuevas_asignaciones_y_conservan_la_mision_previa(self):
        mision = self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-01")
        ServicioAeronaves(self.aeronaves).eliminar(Actor.OPERACIONES, "PDS-01")
        with self.assertRaises(LookupError):
            self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-01")
        ServicioPilotos(self.pilotos).eliminar(Actor.OPERACIONES, "A-01")
        self.aeronaves.guardar(Aeronave("PDS-02", "Otro modelo", EstadoAeronave.DISPONIBLE))
        with self.assertRaises(LookupError):
            self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-02")
        self.assertEqual(self.servicio.consultar(Actor.PILOTO, mision)["nombre_alumno"], "Alicia")
        self.assertIs(mision.aeronave, self.aeronave)

    def test_sustituciones_supervisadas_se_reflejan_en_la_consulta(self):
        mision = self.servicio.crear_supervisada(Actor.OPERACIONES, "A-01", "PDS-01", "I-01")
        self.pilotos.guardar(Alumno("A-02", "Clara", "Teniente"))
        self.pilotos.guardar(Instructor("I-02", "Diego", "Capitán"))
        aeronave = Aeronave("PDS-02", "Otro modelo", EstadoAeronave.DISPONIBLE)
        self.aeronaves.guardar(aeronave)

        self.servicio.modificar(
            Actor.OPERACIONES, mision, id_alumno="A-02", matricula="PDS-02", id_instructor="I-02"
        )
        aeronave.marcar_no_disponible()

        self.assertEqual(self.misiones.listar(), [mision])
        self.assertEqual(
            self.servicio.consultar(Actor.OPERACIONES, mision),
            {
                "tipo": "Supervisado",
                "nombre_alumno": "Clara",
                "rango_alumno": "Teniente",
                "matricula": "PDS-02",
                "modelo": "Otro modelo",
                "estado_aeronave": "No disponible",
                "nombre_instructor": "Diego",
                "rango_instructor": "Capitán",
            },
        )

    def test_puede_cambiar_alumno_con_la_aeronave_vigente_no_disponible(self):
        mision = self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-01")
        reemplazo = Alumno("A-02", "Clara", "Teniente")
        self.pilotos.guardar(reemplazo)
        self.aeronave.marcar_no_disponible()
        self.servicio.modificar(Actor.OPERACIONES, mision, id_alumno=reemplazo.id)

        self.assertIs(mision.alumno, reemplazo)
        self.assertIs(mision.aeronave, self.aeronave)
        datos = self.servicio.consultar(Actor.PILOTO, mision)
        self.assertEqual(datos["tipo"], "Autónomo")
        self.assertNotIn("nombre_instructor", datos)

    def test_sustituciones_invalidas_no_dejan_cambios_parciales(self):
        mision = self.servicio.crear_supervisada(Actor.OPERACIONES, "A-01", "PDS-01", "I-01")
        self.pilotos.guardar(Alumno("A-02", "Clara", "Teniente"))
        self.aeronaves.guardar(Aeronave("PDS-02", "Modelo", EstadoAeronave.NO_DISPONIBLE))
        self.aeronaves.guardar(Aeronave("PDS-03", "Modelo", EstadoAeronave.DISPONIBLE))
        for matricula, id_instructor, error in (
            ("PDS-02", "I-01", ValueError),
            ("PDS-03", "A-02", TypeError),
            ("PDS-03", "I-99", LookupError),
        ):
            with self.subTest(matricula=matricula, id_instructor=id_instructor):
                with self.assertRaises(error):
                    self.servicio.modificar(
                        Actor.OPERACIONES,
                        mision,
                        id_alumno="A-02",
                        matricula=matricula,
                        id_instructor=id_instructor,
                    )
                self.assertIs(mision.alumno, self.alumno)
                self.assertIs(mision.aeronave, self.aeronave)
                self.assertIs(mision.instructor, self.instructor)

    def test_autonoma_no_admite_instructor_y_se_exige_mision_registrada(self):
        mision = EntrenamientoAutonomo(self.alumno, self.aeronave)
        with self.assertRaises(LookupError):
            self.servicio.modificar(Actor.OPERACIONES, mision, id_alumno="A-01")
        with self.assertRaises(LookupError):
            self.servicio.consultar(Actor.PILOTO, mision)
        self.misiones.guardar(mision)
        with self.assertRaises(ValueError):
            self.servicio.modificar(Actor.OPERACIONES, mision, id_instructor="I-01")
        self.assertIsInstance(mision, EntrenamientoAutonomo)

    def test_permisos_de_creacion_sustitucion_y_consulta(self):
        mision = self.servicio.crear_autonoma(Actor.OPERACIONES, "A-01", "PDS-01")
        for actor in (Actor.MANTENIMIENTO, Actor.PILOTO):
            with self.subTest(actor=actor):
                with self.assertRaises(PermissionError):
                    self.servicio.crear_autonoma(actor, "A-01", "PDS-01")
                with self.assertRaises(PermissionError):
                    self.servicio.crear_supervisada(actor, "A-01", "PDS-01", "I-01")
                with self.assertRaises(PermissionError):
                    self.servicio.modificar(actor, mision, id_alumno="A-01")
        with self.assertRaises(PermissionError):
            self.servicio.consultar(Actor.MANTENIMIENTO, mision)
        self.assertEqual(self.misiones.listar(), [mision])
