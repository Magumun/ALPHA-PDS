from functools import lru_cache

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap

_TRAZOS = {
    "aeronaves": (
        ((22, 2), (15, 22), (11, 13), (2, 9), (22, 2)),
        ((22, 2), (11, 13)),
    ),
    "pilotos": (
        ((3, 21), (3, 18), (6, 15), (15, 15), (18, 18), (18, 21)),
        ((20, 15), (22, 18), (22, 21)),
    ),
    "piloto": (((4, 21), (4, 18), (8, 15), (16, 15), (20, 18), (20, 21)),),
    "mantenimiento": (
        (
            (21, 3),
            (16, 8),
            (17, 10),
            (19, 11),
            (23, 7),
            (22, 12),
            (19, 15),
            (15, 15),
            (8, 22),
            (5, 22),
            (3, 20),
            (3, 17),
            (10, 10),
            (10, 6),
            (13, 3),
            (18, 2),
            (21, 3),
        ),
    ),
    "misiones": (
        ((4, 5), (9, 3), (15, 5), (20, 3), (20, 19), (15, 21), (9, 19), (4, 21), (4, 5)),
        ((9, 3), (9, 19)),
        ((15, 5), (15, 21)),
    ),
    "incidencias": (
        ((12, 3), (22, 20), (2, 20), (12, 3)),
        ((12, 9), (12, 13)),
        ((12, 16), (12, 16.3)),
    ),
    "crear": (((12, 5), (12, 19)), ((5, 12), (19, 12))),
    "retirar": (
        ((4, 7), (20, 7)),
        ((9, 4), (15, 4)),
        ((6, 7), (7, 21), (17, 21), (18, 7)),
        ((10, 10), (10, 17)),
        ((14, 10), (14, 17)),
    ),
    "editar": (
        ((4, 16), (16, 4), (20, 8), (8, 20), (4, 20), (4, 16)),
        ((14, 6), (18, 10)),
    ),
    "consultar": (((14, 14), (21, 21)),),
    "autorizar": (((4, 12), (9, 17), (20, 6)),),
    "continuar": (((4, 12), (19, 12)), ((13, 6), (19, 12), (13, 18))),
    "volver": (((20, 12), (5, 12)), ((11, 6), (5, 12), (11, 18))),
}


@lru_cache
def icono(nombre: str, color: str, tamano: int = 20) -> QIcon:
    imagen = QPixmap(tamano * 2, tamano * 2)
    imagen.setDevicePixelRatio(2)
    imagen.fill(Qt.GlobalColor.transparent)
    pintor = QPainter(imagen)
    pintor.setRenderHint(QPainter.RenderHint.Antialiasing)
    pintor.scale(tamano / 24, tamano / 24)
    pintor.setPen(
        QPen(
            QColor(color),
            1.65,
            Qt.PenStyle.SolidLine,
            Qt.PenCapStyle.RoundCap,
            Qt.PenJoinStyle.RoundJoin,
        )
    )
    for trazo in _TRAZOS[nombre]:
        ruta = QPainterPath(QPointF(*trazo[0]))
        for punto in trazo[1:]:
            ruta.lineTo(QPointF(*punto))
        pintor.drawPath(ruta)
    if nombre == "pilotos":
        pintor.drawEllipse(QPointF(10.5, 8), 3.5, 3.5)
        pintor.drawArc(15, 4, 5, 7, -90 * 16, 180 * 16)
    if nombre == "piloto":
        pintor.drawEllipse(QPointF(12, 8), 3.5, 3.5)
    if nombre == "consultar":
        pintor.drawEllipse(QPointF(10, 10), 6, 6)
    pintor.end()
    return QIcon(imagen)
