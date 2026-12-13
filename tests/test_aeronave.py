import unittest

from dominio.aeronave import Aeronave, EstadoAeronave


class TestAeronave(unittest.TestCase):
    """RF-01, RF-07, RF-09, RF-10 y RF-14."""

    def test_conserva_los_datos_en_cada_estado_acordado(self):
        for estado, disponible in (
            (EstadoAeronave.DISPONIBLE, True),
            (EstadoAeronave.NO_DISPONIBLE, False),
            (EstadoAeronave.EN_MANTENIMIENTO, False),
        ):
            with self.subTest(estado=estado):
                aeronave = Aeronave("PDS-01", "Modelo de prueba", estado)
                self.assertEqual(aeronave.matricula, "PDS-01")
                self.assertEqual(aeronave.modelo, "Modelo de prueba")
                self.assertIs(aeronave.estado, estado)
                self.assertIs(aeronave.esta_disponible(), disponible)

    def test_rechaza_tipos_incorrectos(self):
        for datos in (
            (1, "Modelo", EstadoAeronave.DISPONIBLE),
            ("PDS-01", None, EstadoAeronave.DISPONIBLE),
            ("PDS-01", "Modelo", "Disponible"),
        ):
            with self.subTest(datos=datos), self.assertRaises(TypeError):
                Aeronave(*datos)

    def test_marcar_no_disponible_aplica_el_bloqueo(self):
        aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)
        aeronave.marcar_no_disponible()
        self.assertIs(aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_recuperar_disponibilidad_aplica_la_transicion_explicita(self):
        aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.NO_DISPONIBLE)
        aeronave.recuperar_disponibilidad()
        self.assertIs(aeronave.estado, EstadoAeronave.DISPONIBLE)
