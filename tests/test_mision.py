import unittest

from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.mision import EntrenamientoAutonomo, EntrenamientoSupervisado, Mision
from dominio.piloto import Alumno, Instructor


class TestMision(unittest.TestCase):
    """RF-05 a RF-08, RF-12, RF-15 y RF-16."""

    def setUp(self):
        self.alumno = Alumno("A-1", "Alicia", "Teniente")
        self.instructor = Instructor("I-1", "Bruno", "Capitán")
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)

    def test_crea_las_dos_modalidades_con_las_referencias_recibidas(self):
        autonoma = EntrenamientoAutonomo(self.alumno, self.aeronave)
        supervisada = EntrenamientoSupervisado(self.alumno, self.aeronave, self.instructor)

        for mision in (autonoma, supervisada):
            with self.subTest(modalidad=type(mision)):
                self.assertIsInstance(mision, Mision)
                self.assertIs(mision.alumno, self.alumno)
                self.assertIs(mision.aeronave, self.aeronave)
        self.assertFalse(hasattr(autonoma, "instructor"))
        self.assertIs(supervisada.instructor, self.instructor)

    def test_mision_base_no_es_una_modalidad_instanciable(self):
        with self.assertRaises(TypeError):
            Mision(self.alumno, self.aeronave)

    def test_rechaza_tipos_incorrectos_al_crear_una_mision(self):
        with self.assertRaises(TypeError):
            EntrenamientoAutonomo(self.instructor, self.aeronave)
        with self.assertRaises(TypeError):
            EntrenamientoAutonomo(self.alumno, None)
        with self.assertRaises(TypeError):
            EntrenamientoSupervisado(self.instructor, self.aeronave, self.instructor)
        with self.assertRaises(TypeError):
            EntrenamientoSupervisado(self.alumno, self.aeronave, self.alumno)

    def test_supervisada_exige_instructor_y_autonoma_no_lo_admite(self):
        with self.assertRaises(TypeError):
            EntrenamientoSupervisado(self.alumno, self.aeronave)
        with self.assertRaises(TypeError):
            EntrenamientoSupervisado(self.alumno, self.aeronave, None)
        with self.assertRaises(TypeError):
            EntrenamientoAutonomo(self.alumno, self.aeronave, self.instructor)
        autonoma = EntrenamientoAutonomo(self.alumno, self.aeronave)
        with self.assertRaises(TypeError):
            autonoma.modificar(instructor=self.instructor)

    def test_rechaza_aeronaves_no_disponibles_en_ambas_modalidades(self):
        for estado in (EstadoAeronave.NO_DISPONIBLE, EstadoAeronave.EN_MANTENIMIENTO):
            with self.subTest(estado=estado):
                aeronave = Aeronave("PDS-02", "Modelo", estado)
                with self.assertRaises(ValueError):
                    EntrenamientoAutonomo(self.alumno, aeronave)
                with self.assertRaises(ValueError):
                    EntrenamientoSupervisado(self.alumno, aeronave, self.instructor)

    def test_modifica_alumno_y_aeronave_de_una_autonoma(self):
        mision = EntrenamientoAutonomo(self.alumno, self.aeronave)
        otro_alumno = Alumno("A-2", "Clara", "Teniente")
        otra_aeronave = Aeronave("PDS-02", "Otro modelo", EstadoAeronave.DISPONIBLE)

        mision.modificar(alumno=otro_alumno, aeronave=otra_aeronave)

        self.assertIsInstance(mision, EntrenamientoAutonomo)
        self.assertIs(mision.alumno, otro_alumno)
        self.assertIs(mision.aeronave, otra_aeronave)

    def test_modifica_las_tres_asignaciones_de_una_supervisada(self):
        mision = EntrenamientoSupervisado(self.alumno, self.aeronave, self.instructor)
        otro_alumno = Alumno("A-2", "Clara", "Teniente")
        otro_instructor = Instructor("I-2", "Diego", "Capitán")
        otra_aeronave = Aeronave("PDS-02", "Otro modelo", EstadoAeronave.DISPONIBLE)

        mision.modificar(alumno=otro_alumno, aeronave=otra_aeronave, instructor=otro_instructor)
        otra_aeronave.marcar_no_disponible()

        self.assertIsInstance(mision, EntrenamientoSupervisado)
        self.assertIs(mision.alumno, otro_alumno)
        self.assertIs(mision.aeronave, otra_aeronave)
        self.assertIs(mision.instructor, otro_instructor)
        self.assertIs(mision.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_cambia_pilotos_con_la_aeronave_vigente_no_disponible(self):
        mision = EntrenamientoSupervisado(self.alumno, self.aeronave, self.instructor)
        otro_alumno = Alumno("A-2", "Clara", "Teniente")
        otro_instructor = Instructor("I-2", "Diego", "Capitán")
        self.aeronave.marcar_no_disponible()

        mision.modificar(alumno=otro_alumno, aeronave=None)
        mision.modificar(instructor=otro_instructor, aeronave=self.aeronave)

        self.assertIs(mision.alumno, otro_alumno)
        self.assertIs(mision.aeronave, self.aeronave)
        self.assertIs(mision.instructor, otro_instructor)

    def test_rechaza_sustitucion_de_alumno_por_instructor(self):
        mision = EntrenamientoAutonomo(self.alumno, self.aeronave)
        with self.assertRaises(TypeError):
            mision.modificar(alumno=self.instructor)
        self.assertIs(mision.alumno, self.alumno)

    def test_rechaza_aeronave_invalida_sin_sustituir_el_alumno(self):
        mision = EntrenamientoAutonomo(self.alumno, self.aeronave)
        otro_alumno = Alumno("A-2", "Clara", "Teniente")
        for estado in (EstadoAeronave.NO_DISPONIBLE, EstadoAeronave.EN_MANTENIMIENTO):
            with self.subTest(estado=estado):
                aeronave = Aeronave("PDS-02", "Modelo", estado)
                with self.assertRaises(ValueError):
                    mision.modificar(alumno=otro_alumno, aeronave=aeronave)
                self.assertIs(mision.alumno, self.alumno)
                self.assertIs(mision.aeronave, self.aeronave)

    def test_rechaza_instructor_invalido_sin_cambios_parciales(self):
        mision = EntrenamientoSupervisado(self.alumno, self.aeronave, self.instructor)
        otro_alumno = Alumno("A-2", "Clara", "Teniente")
        otra_aeronave = Aeronave("PDS-02", "Modelo", EstadoAeronave.DISPONIBLE)

        with self.assertRaises(TypeError):
            mision.modificar(alumno=otro_alumno, aeronave=otra_aeronave, instructor=self.alumno)

        self.assertIs(mision.alumno, self.alumno)
        self.assertIs(mision.aeronave, self.aeronave)
        self.assertIs(mision.instructor, self.instructor)
