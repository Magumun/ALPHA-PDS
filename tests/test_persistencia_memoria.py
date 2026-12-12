import unittest

from adaptadores.persistencia.memoria import (
    RepositorioAeronavesEnMemoria,
    RepositorioIncidenciasEnMemoria,
    RepositorioMisionesEnMemoria,
    RepositorioPilotosEnMemoria,
)
from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.incidencia import ClasificacionIncidencia, EstadoIncidencia, Incidencia
from dominio.mision import EntrenamientoAutonomo, EntrenamientoSupervisado
from dominio.piloto import Alumno, Instructor


class TestRepositorioAeronavesEnMemoria(unittest.TestCase):
    """Persistencia de aeronaves para RF-01, RF-02 y RF-13."""

    def setUp(self):
        self.repositorio = RepositorioAeronavesEnMemoria()
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)

    def test_busca_y_elimina_por_matricula(self):
        otra_aeronave = Aeronave("PDS-02", "Modelo", EstadoAeronave.DISPONIBLE)
        self.assertIsNone(self.repositorio.buscar_por_matricula(self.aeronave.matricula))
        self.repositorio.guardar(self.aeronave)
        self.repositorio.guardar(otra_aeronave)

        self.assertIs(
            self.repositorio.buscar_por_matricula(self.aeronave.matricula), self.aeronave
        )
        self.assertTrue(self.repositorio.eliminar(self.aeronave.matricula))
        self.assertFalse(self.repositorio.eliminar(self.aeronave.matricula))
        self.assertIsNone(self.repositorio.buscar_por_matricula(self.aeronave.matricula))
        self.assertEqual(self.repositorio.listar(), [otra_aeronave])

    def test_guardar_la_misma_matricula_actualiza_la_entrada(self):
        actualizada = Aeronave(
            self.aeronave.matricula, "Modelo", EstadoAeronave.EN_MANTENIMIENTO
        )
        self.repositorio.guardar(self.aeronave)
        self.repositorio.guardar(actualizada)

        self.assertIs(
            self.repositorio.buscar_por_matricula(actualizada.matricula), actualizada
        )
        self.assertEqual(self.repositorio.listar(), [actualizada])


class TestRepositorioPilotosEnMemoria(unittest.TestCase):
    """Persistencia de pilotos para RF-03, RF-04 y RF-13."""

    def setUp(self):
        self.repositorio = RepositorioPilotosEnMemoria()
        self.alumno = Alumno("A-01", "Alicia", "Teniente")

    def test_busca_y_elimina_por_id(self):
        instructor = Instructor("I-01", "Bruno", "Capitán")
        self.assertIsNone(self.repositorio.buscar_por_id(self.alumno.id))
        self.repositorio.guardar(self.alumno)
        self.repositorio.guardar(instructor)

        self.assertIs(self.repositorio.buscar_por_id(self.alumno.id), self.alumno)
        self.assertIs(self.repositorio.buscar_por_id(instructor.id), instructor)
        self.assertTrue(self.repositorio.eliminar(self.alumno.id))
        self.assertFalse(self.repositorio.eliminar(self.alumno.id))
        self.assertIsNone(self.repositorio.buscar_por_id(self.alumno.id))
        self.assertEqual(self.repositorio.listar(), [instructor])

    def test_guardar_el_mismo_id_actualiza_la_entrada(self):
        actualizado = Alumno(self.alumno.id, self.alumno.nombre, "Capitán")
        self.repositorio.guardar(self.alumno)
        self.repositorio.guardar(actualizado)

        self.assertIs(self.repositorio.buscar_por_id(actualizado.id), actualizado)
        self.assertEqual(self.repositorio.listar(), [actualizado])


class TestRepositorioMisionesEnMemoria(unittest.TestCase):
    """Persistencia de misiones para RF-05, RF-06 y RF-12."""

    def setUp(self):
        self.repositorio = RepositorioMisionesEnMemoria()
        self.alumno = Alumno("A-01", "Alicia", "Teniente")
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)

    def test_guardar_de_nuevo_conserva_la_mision_con_su_asignacion_vigente(self):
        instructor = Instructor("I-01", "Bruno", "Capitán")
        mision = EntrenamientoSupervisado(self.alumno, self.aeronave, instructor)
        self.repositorio.guardar(mision)
        otro_alumno = Alumno("A-02", "Clara", "Teniente")

        mision.modificar(alumno=otro_alumno)
        self.repositorio.guardar(mision)

        registrada, = self.repositorio.listar()
        self.assertIs(registrada, mision)
        self.assertIs(registrada.alumno, otro_alumno)

    def test_conserva_misiones_distintas_con_los_mismos_datos(self):
        primera = EntrenamientoAutonomo(self.alumno, self.aeronave)
        segunda = EntrenamientoAutonomo(self.alumno, self.aeronave)
        self.repositorio.guardar(primera)
        self.repositorio.guardar(segunda)

        self.assertEqual(self.repositorio.listar(), [primera, segunda])


class TestRepositorioIncidenciasEnMemoria(unittest.TestCase):
    """Persistencia de incidencias para RF-09 a RF-11 y RF-14."""

    def setUp(self):
        self.repositorio = RepositorioIncidenciasEnMemoria()
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)

    def test_guardar_de_nuevo_conserva_la_incidencia_con_su_estado_vigente(self):
        incidencia = Incidencia(
            self.aeronave, EstadoIncidencia.ABIERTA, ClasificacionIncidencia.BLOQUEANTE
        )
        self.repositorio.guardar(incidencia)
        incidencia.modificar(EstadoIncidencia.CERRADA)
        self.repositorio.guardar(incidencia)

        registrada, = self.repositorio.listar()
        self.assertIs(registrada, incidencia)
        self.assertIs(registrada.estado, EstadoIncidencia.CERRADA)

    def test_conserva_incidencias_distintas_con_los_mismos_datos(self):
        primera = Incidencia(self.aeronave, EstadoIncidencia.CERRADA)
        segunda = Incidencia(self.aeronave, EstadoIncidencia.CERRADA)
        self.repositorio.guardar(primera)
        self.repositorio.guardar(segunda)

        self.assertEqual(self.repositorio.listar(), [primera, segunda])

    def test_lista_incidencias_por_referencia_de_aeronave_en_todos_los_estados(self):
        otra_aeronave = Aeronave(
            self.aeronave.matricula, self.aeronave.modelo, self.aeronave.estado
        )
        abierta = Incidencia(
            self.aeronave, EstadoIncidencia.ABIERTA, ClasificacionIncidencia.BLOQUEANTE
        )
        cerrada = Incidencia(self.aeronave, EstadoIncidencia.CERRADA)
        otra_incidencia = Incidencia(otra_aeronave, EstadoIncidencia.CERRADA)
        for incidencia in (abierta, cerrada, otra_incidencia):
            self.repositorio.guardar(incidencia)

        listado = self.repositorio.listar_por_aeronave(self.aeronave)
        self.assertEqual(listado, [abierta, cerrada])
        self.assertEqual(self.repositorio.listar_por_aeronave(otra_aeronave), [otra_incidencia])
        listado.clear()
        self.assertEqual(self.repositorio.listar_por_aeronave(self.aeronave), [abierta, cerrada])


class TestListadosEnMemoria(unittest.TestCase):
    def test_los_listados_y_las_instancias_de_repositorio_son_independientes(self):
        aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)
        alumno = Alumno("A-01", "Alicia", "Teniente")
        for clase, entidad in (
            (RepositorioAeronavesEnMemoria, aeronave),
            (RepositorioPilotosEnMemoria, alumno),
            (RepositorioMisionesEnMemoria, EntrenamientoAutonomo(alumno, aeronave)),
            (RepositorioIncidenciasEnMemoria, Incidencia(aeronave, EstadoIncidencia.CERRADA)),
        ):
            with self.subTest(repositorio=clase.__name__):
                repositorio = clase()
                repositorio.guardar(entidad)
                listado = repositorio.listar()
                self.assertIs(listado[0], entidad)
                listado.clear()
                self.assertEqual(repositorio.listar(), [entidad])
                self.assertEqual(clase().listar(), [])
