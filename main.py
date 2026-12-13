import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication

from adaptadores.gui.bienvenida import NOMBRE_APLICACION
from adaptadores.gui.ventana import VentanaSIGEA
from adaptadores.persistencia.memoria import (
    RepositorioAeronavesEnMemoria,
    RepositorioIncidenciasEnMemoria,
    RepositorioMisionesEnMemoria,
    RepositorioPilotosEnMemoria,
)
from aplicacion.servicio_aeronaves import ServicioAeronaves
from aplicacion.servicio_incidencias import ServicioIncidencias
from aplicacion.servicio_misiones import ServicioMisiones
from aplicacion.servicio_pilotos import ServicioPilotos


def crear_ventana() -> VentanaSIGEA:
    aeronaves = RepositorioAeronavesEnMemoria()
    pilotos = RepositorioPilotosEnMemoria()
    misiones = RepositorioMisionesEnMemoria()
    incidencias = RepositorioIncidenciasEnMemoria()
    return VentanaSIGEA(
        ServicioAeronaves(aeronaves),
        ServicioPilotos(pilotos),
        ServicioMisiones(misiones, pilotos, aeronaves),
        ServicioIncidencias(incidencias, aeronaves),
    )


def main() -> int:
    aplicacion = QApplication(sys.argv)
    aplicacion.setStyle("Fusion")
    aplicacion.setApplicationName(NOMBRE_APLICACION)
    aplicacion.setStyleSheet(
        Path(__file__)
        .with_name("adaptadores")
        .joinpath("gui", "estilos.qss")
        .read_text(encoding="utf-8")
    )
    ventana = crear_ventana()
    ventana.show()
    return aplicacion.exec()


if __name__ == "__main__":
    sys.exit(main())
