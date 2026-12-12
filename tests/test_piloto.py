import unittest

from dominio.piloto import Alumno, Instructor, Piloto


class TestPiloto(unittest.TestCase):
    """RF-03 y datos de piloto del RF-13."""

    def test_alumno_e_instructor_heredan_los_datos_de_piloto(self):
        for clase, otra_clase in ((Alumno, Instructor), (Instructor, Alumno)):
            with self.subTest(clase=clase):
                piloto = clase("ID-SENSIBLE", "Alicia", "Teniente")
                self.assertIsInstance(piloto, Piloto)
                self.assertNotIsInstance(piloto, otra_clase)
                self.assertEqual(piloto.id, "ID-SENSIBLE")
                self.assertEqual(piloto.nombre, "Alicia")
                self.assertEqual(piloto.rango, "Teniente")
                self.assertNotIn(piloto.id, repr(piloto))
                self.assertNotIn(piloto.id, str(piloto))

    def test_rechaza_campos_que_no_son_texto(self):
        for datos in ((1, "Alicia", "Teniente"), ("ID", None, "Teniente"), ("ID", "Alicia", 1)):
            with self.subTest(datos=datos), self.assertRaises(TypeError):
                Alumno(*datos)
