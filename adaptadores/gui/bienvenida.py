from PySide6.QtCore import QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from aplicacion.actor import Actor

from .componentes import etiqueta
from .iconos import icono

NOMBRE_APLICACION = "SIGEA"
NOMBRE_COMPLETO = "Sistema Integrado de Gestión de Escuadrón Aéreo"

_PERFILES = {
    Actor.OPERACIONES: (
        "misiones",
        "#24598a",
        "operaciones",
        "Flota, pilotos, misiones e incidencias.",
    ),
    Actor.MANTENIMIENTO: (
        "mantenimiento",
        "#895211",
        "mantenimiento",
        "Incidencias y disponibilidad de aeronaves.",
    ),
    Actor.PILOTO: ("piloto", "#116d70", "piloto", "Consulta de aeronaves, pilotos y misiones."),
}


class _IlustracionAerea(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setFixedSize(272, 184)
        self._avion = icono("aeronaves", "#c2efee", 54).pixmap(54, 54)

    def paintEvent(self, _evento) -> None:
        pintor = QPainter(self)
        pintor.setRenderHint(QPainter.RenderHint.Antialiasing)
        pintor.scale(self.width() / 272, self.height() / 184)
        centro = QPointF(146, 92)
        pintor.setPen(QPen(QColor("#40717f"), 1))
        for radio in (34, 60, 85):
            pintor.drawEllipse(centro, radio, radio)
        pintor.setPen(QPen(QColor("#345d71"), 1, Qt.PenStyle.DashLine))
        pintor.drawLine(QPointF(30, 92), QPointF(262, 92))
        pintor.drawLine(QPointF(146, 1), QPointF(146, 183))
        pintor.setPen(QPen(QColor("#72b8bd"), 1.4))
        pintor.drawArc(QRectF(61, 7, 170, 170), 29 * 16, 53 * 16)
        pintor.setPen(Qt.PenStyle.NoPen)
        pintor.setBrush(QColor("#8ed1c8"))
        for punto in (QPointF(104, 49), QPointF(215, 142), QPointF(146, 177)):
            pintor.drawEllipse(punto, 3, 3)
        pintor.drawPixmap(119, 65, self._avion)
        pintor.end()


class _TarjetaPerfil(QPushButton):
    def __init__(self, actor: Actor) -> None:
        super().__init__()
        simbolo, color, estilo, descripcion = _PERFILES[actor]
        self.setObjectName("tarjetaPerfil")
        self.setProperty("perfil", estilo)
        self.setAccessibleName(actor.value)
        self.setAccessibleDescription(descripcion)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._layout = QGridLayout(self)
        self._layout.setHorizontalSpacing(12)
        self._layout.setVerticalSpacing(7)
        self._insignia = etiqueta("", "iconoPerfil")
        self._insignia.setProperty("perfil", estilo)
        self._insignia.setFixedSize(40, 40)
        self._insignia.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._insignia.setPixmap(icono(simbolo, color, 22).pixmap(22, 22))
        self._titulo = etiqueta(actor.value, "tituloPerfil")
        self._titulo.setWordWrap(True)
        self._resumen = etiqueta(descripcion, "descripcionPerfil")
        self._resumen.setWordWrap(True)
        self._flecha = etiqueta("")
        self._flecha.setPixmap(icono("continuar", color, 20).pixmap(20, 20))
        for elemento in (self._insignia, self._titulo, self._resumen, self._flecha):
            elemento.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

    def ajustar(self, compacta: bool) -> None:
        for elemento in (self._insignia, self._titulo, self._resumen, self._flecha):
            self._layout.removeWidget(elemento)
        self._layout.setColumnStretch(0, 0 if compacta else 1)
        self._layout.setColumnStretch(1, 1 if compacta else 0)
        self._layout.setRowStretch(3, 0 if compacta else 1)
        self._layout.setContentsMargins(18, 12 if compacta else 17, 18, 12 if compacta else 17)
        if compacta:
            self.setMinimumHeight(84)
            self._layout.addWidget(self._insignia, 0, 0, 2, 1, Qt.AlignmentFlag.AlignVCenter)
            self._layout.addWidget(self._titulo, 0, 1)
            self._layout.addWidget(self._resumen, 1, 1)
            self._layout.addWidget(self._flecha, 0, 2, 2, 1, Qt.AlignmentFlag.AlignVCenter)
        else:
            self.setMinimumHeight(155)
            self._layout.addWidget(self._insignia, 0, 0, Qt.AlignmentFlag.AlignLeft)
            self._layout.addWidget(self._flecha, 0, 1, Qt.AlignmentFlag.AlignTop)
            self._layout.addWidget(self._titulo, 1, 0, 1, 2)
            self._layout.addWidget(self._resumen, 2, 0, 1, 2)

    def keyPressEvent(self, evento) -> None:
        if evento.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.click()
            evento.accept()
            return
        super().keyPressEvent(evento)


class Bienvenida(QScrollArea):
    perfil_elegido = Signal(Actor)

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("desplazamientoBienvenida")
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        pagina = QWidget()
        pagina.setObjectName("bienvenida")
        layout_pagina = QVBoxLayout(pagina)
        layout_pagina.setContentsMargins(32, 29, 32, 26)
        layout_pagina.setSpacing(0)
        contenido = QWidget()
        contenido.setMaximumWidth(1100)
        layout = QVBoxLayout(contenido)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(18)
        layout.addWidget(self._cabecera())
        layout.addSpacing(5)
        layout.addWidget(etiqueta("Selecciona un perfil", "tituloBienvenida"))

        self._tarjetas = QGridLayout()
        self._tarjetas.setSpacing(13)
        self._botones: dict[Actor, _TarjetaPerfil] = {}
        for actor in _PERFILES:
            tarjeta = _TarjetaPerfil(actor)
            tarjeta.clicked.connect(
                lambda _marcada=False, perfil=actor: self.perfil_elegido.emit(perfil)
            )
            self._botones[actor] = tarjeta
        layout.addLayout(self._tarjetas)
        nota = etiqueta(
            "Los datos se conservan al cambiar de perfil durante esta sesión.", "notaBienvenida"
        )
        nota.setWordWrap(True)
        layout.addWidget(nota)
        carril = QHBoxLayout()
        carril.addStretch()
        carril.addWidget(contenido, 100)
        carril.addStretch()
        layout_pagina.addLayout(carril)
        layout_pagina.addStretch()
        self._columnas = 0
        self._distribuir_tarjetas(3)
        self.setWidget(pagina)

    def _cabecera(self) -> QWidget:
        hero = QFrame()
        hero.setObjectName("cabeceraBienvenida")
        layout = QHBoxLayout(hero)
        layout.setContentsMargins(30, 16, 14, 16)
        layout.setSpacing(12)
        marca = QVBoxLayout()
        marca.setSpacing(10)
        marca.addStretch()
        linea = QHBoxLayout()
        linea.setSpacing(13)
        insignia = etiqueta("", "iconoMarca")
        insignia.setFixedSize(45, 45)
        insignia.setAlignment(Qt.AlignmentFlag.AlignCenter)
        insignia.setPixmap(icono("aeronaves", "#e7ffff", 27).pixmap(27, 27))
        linea.addWidget(insignia)
        linea.addWidget(etiqueta(NOMBRE_APLICACION, "marcaBienvenida"), 1)
        marca.addLayout(linea)
        subtitulo = etiqueta(NOMBRE_COMPLETO, "nombreCompleto")
        subtitulo.setWordWrap(True)
        marca.addWidget(subtitulo)
        marca.addStretch()
        layout.addLayout(marca, 1)
        self._ilustracion = _IlustracionAerea()
        layout.addWidget(self._ilustracion)
        return hero

    def enfocar_perfil(self, actor: Actor) -> None:
        tarjeta = self._botones[actor]
        tarjeta.setFocus(Qt.FocusReason.OtherFocusReason)
        self.ensureWidgetVisible(tarjeta, 16, 16)

    def resizeEvent(self, evento) -> None:
        super().resizeEvent(evento)
        self._distribuir_tarjetas(1 if self.viewport().width() < 900 else 3)

    def _distribuir_tarjetas(self, columnas: int) -> None:
        if columnas == self._columnas:
            return
        self._columnas = columnas
        compacta = columnas == 1
        ancho, alto = (178, 120) if compacta else (272, 184)
        self._ilustracion.setFixedSize(ancho, alto)
        for i in range(3):
            self._tarjetas.setColumnStretch(i, 1 if i < columnas else 0)
        for i, tarjeta in enumerate(self._botones.values()):
            tarjeta.ajustar(compacta)
            self._tarjetas.addWidget(tarjeta, i // columnas, i % columnas)
