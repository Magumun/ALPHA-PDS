import unittest

from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.incidencia import ClasificacionIncidencia, EstadoIncidencia, Incidencia


class TestIncidencia(unittest.TestCase):
    """RF-09 a RF-11 y condición de bloqueo del RF-14."""

    def setUp(self):
        self.aeronave = Aeronave("PDS-01", "Modelo", EstadoAeronave.DISPONIBLE)

    def test_crea_incidencias_con_estados_y_clasificaciones_acordados(self):
        for estado, clasificacion, bloqueante in (
            (EstadoIncidencia.ABIERTA, ClasificacionIncidencia.BLOQUEANTE, True),
            (EstadoIncidencia.ABIERTA, ClasificacionIncidencia.NO_BLOQUEANTE, False),
            (EstadoIncidencia.CERRADA, None, False),
        ):
            with self.subTest(estado=estado, clasificacion=clasificacion):
                incidencia = Incidencia(self.aeronave, estado, clasificacion)
                self.assertIs(incidencia.aeronave, self.aeronave)
                self.assertIs(incidencia.estado, estado)
                self.assertIs(incidencia.clasificacion, clasificacion)
                self.assertIs(incidencia.es_bloqueante_abierta(), bloqueante)

    def test_rechaza_apertura_sin_clasificacion(self):
        with self.assertRaises(ValueError):
            Incidencia(self.aeronave, EstadoIncidencia.ABIERTA)

    def test_rechaza_aeronave_de_tipo_incorrecto(self):
        with self.assertRaises(TypeError):
            Incidencia(None, EstadoIncidencia.CERRADA)

    def test_reclasificar_como_bloqueante_expone_la_condicion_al_servicio(self):
        incidencia = Incidencia(
            self.aeronave, EstadoIncidencia.ABIERTA, ClasificacionIncidencia.NO_BLOQUEANTE
        )
        self.assertFalse(incidencia.es_bloqueante_abierta())

        incidencia.modificar(EstadoIncidencia.ABIERTA, ClasificacionIncidencia.BLOQUEANTE)

        self.assertIs(incidencia.clasificacion, ClasificacionIncidencia.BLOQUEANTE)
        self.assertTrue(incidencia.es_bloqueante_abierta())
        self.assertIs(incidencia.aeronave.estado, EstadoAeronave.DISPONIBLE)

    def test_cerrar_limpia_la_clasificacion_sin_recuperar_disponibilidad(self):
        incidencia = Incidencia(
            self.aeronave, EstadoIncidencia.ABIERTA, ClasificacionIncidencia.BLOQUEANTE
        )
        self.aeronave.marcar_no_disponible()

        incidencia.modificar(EstadoIncidencia.CERRADA)

        self.assertIs(incidencia.estado, EstadoIncidencia.CERRADA)
        self.assertIsNone(incidencia.clasificacion)
        self.assertFalse(incidencia.es_bloqueante_abierta())
        self.assertIs(incidencia.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_reclasificar_como_no_bloqueante_no_recupera_disponibilidad(self):
        incidencia = Incidencia(
            self.aeronave, EstadoIncidencia.ABIERTA, ClasificacionIncidencia.BLOQUEANTE
        )
        self.aeronave.marcar_no_disponible()

        incidencia.modificar(EstadoIncidencia.ABIERTA, ClasificacionIncidencia.NO_BLOQUEANTE)

        self.assertFalse(incidencia.es_bloqueante_abierta())
        self.assertIs(incidencia.aeronave.estado, EstadoAeronave.NO_DISPONIBLE)

    def test_rechaza_cambios_invalidos_sin_alterar_la_incidencia(self):
        incidencia = Incidencia(self.aeronave, EstadoIncidencia.CERRADA)
        for estado, clasificacion, error in (
            (EstadoIncidencia.ABIERTA, None, ValueError),
            (EstadoIncidencia.ABIERTA, "Bloqueante", TypeError),
            ("Abierta", ClasificacionIncidencia.BLOQUEANTE, TypeError),
        ):
            with self.subTest(estado=estado, clasificacion=clasificacion):
                with self.assertRaises(error):
                    incidencia.modificar(estado, clasificacion)
                self.assertIs(incidencia.estado, EstadoIncidencia.CERRADA)
                self.assertIsNone(incidencia.clasificacion)
                self.assertIs(incidencia.aeronave.estado, EstadoAeronave.DISPONIBLE)
