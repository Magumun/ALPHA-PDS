from collections.abc import Callable
from html import escape

from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (
    QAbstractItemView,
    QBoxLayout,
    QComboBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QStackedWidget,
    QStyle,
    QStyledItemDelegate,
    QStyleOptionViewItem,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from .iconos import icono

_ESTADOS = {
    "Disponible": ("#e3f6ed", "#176449"),
    "No disponible": ("#fce9eb", "#a52c46"),
    "En mantenimiento": ("#fff1d9", "#82500e"),
    "Abierta": ("#fff1d9", "#82500e"),
    "Cerrada": ("#eef2f7", "#4b5e76"),
    "Bloqueante": ("#fce9eb", "#a52c46"),
    "No bloqueante": ("#e5f3f5", "#236471"),
}


def etiqueta(texto: str, estilo: str = "") -> QLabel:
    control = QLabel(texto)
    control.setTextFormat(Qt.TextFormat.PlainText)
    control.setObjectName(estilo)
    return control


def boton(texto: str, estilo: str = "secundario", simbolo: str | None = None) -> QPushButton:
    control = QPushButton(texto)
    control.setObjectName(estilo)
    control.setCursor(Qt.CursorShape.PointingHandCursor)
    if simbolo:
        control.setIcon(icono(simbolo, "#ffffff" if estilo == "primario" else "#3b5572"))
        control.setIconSize(QSize(17, 17))
    return control


class Selector(QComboBox):
    def __init__(self, opciones: list[tuple[str, str | None]], inicial: str | None = None) -> None:
        super().__init__()
        self.setPlaceholderText("Seleccionar…")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        textos = [texto for texto, _ in opciones]
        if len(set(textos)) < len(textos):
            textos = [f"{i}. {texto}" for i, texto in enumerate(textos, 1)]
        for texto, (_, valor) in zip(textos, opciones):
            self.addItem(texto, valor)
        indice = next((i for i, (_, valor) in enumerate(opciones) if valor == inicial), -1)
        self.setCurrentIndex(indice)

    def valor(self) -> str | None:
        return self.currentData()

    def requerido(self, mensaje: str) -> str:
        valor = self.valor()
        if valor is None:
            raise ValueError(mensaje)
        return valor

    def paintEvent(self, evento) -> None:
        super().paintEvent(evento)
        pintor = QPainter(self)
        pintor.setRenderHint(QPainter.RenderHint.Antialiasing)
        pintor.setPen(
            QPen(
                QColor("#405976"),
                1.5,
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
                Qt.PenJoinStyle.RoundJoin,
            )
        )
        x, y = self.width() - 15, self.height() / 2
        flecha = QPainterPath(QPointF(x - 4, y - 2))
        flecha.lineTo(x, y + 2)
        flecha.lineTo(x + 4, y - 2)
        pintor.drawPath(flecha)
        pintor.end()


class Formulario(QDialog):
    def __init__(self, padre: QWidget, titulo: str, simbolo: str, detalle: str = "") -> None:
        super().__init__(padre)
        self.setWindowTitle(titulo)
        self.setWindowModality(Qt.WindowModality.WindowModal)
        self.setMinimumWidth(420)
        self.resize(500, 300)
        self.setObjectName("formulario")
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(26, 24, 26, 22)
        self._layout.setSpacing(14)

        cabecera = QHBoxLayout()
        cabecera.setSpacing(13)
        insignia = etiqueta("", "iconoFormulario")
        insignia.setFixedSize(44, 44)
        insignia.setAlignment(Qt.AlignmentFlag.AlignCenter)
        insignia.setPixmap(icono(simbolo, "#116d70", 23).pixmap(23, 23))
        cabecera.addWidget(insignia, alignment=Qt.AlignmentFlag.AlignTop)
        textos = QVBoxLayout()
        textos.setSpacing(3)
        textos.addWidget(etiqueta(titulo, "tituloFormulario"))
        if detalle:
            observacion = etiqueta(detalle, "muted")
            observacion.setWordWrap(True)
            textos.addWidget(observacion)
        cabecera.addLayout(textos, 1)
        self._layout.addLayout(cabecera)
        self._layout.addSpacing(3)
        self._campos = QVBoxLayout()
        self._campos.setSpacing(10)
        self._layout.addLayout(self._campos)
        self._error = etiqueta("", "errorFormulario")
        self._error.setWordWrap(True)
        self._error.hide()
        self._layout.addWidget(self._error)
        self._layout.addStretch()

    def campo(self, nombre: str, *, sensible: bool = False) -> QLineEdit:
        entrada = QLineEdit()
        if sensible:
            entrada.setEchoMode(QLineEdit.EchoMode.Password)
        entrada.textChanged.connect(self._error.hide)
        self._agregar(nombre, entrada)
        return entrada

    def opciones(
        self, nombre: str, opciones: list[tuple[str, str | None]], inicial: str | None = None
    ) -> tuple[Selector, QWidget]:
        selector = Selector(opciones, inicial)
        selector.currentIndexChanged.connect(self._error.hide)
        return selector, self._agregar(nombre, selector)

    def dato(self, nombre: str, valor: str) -> None:
        contenido = etiqueta(valor, "valorDetalle")
        contenido.setWordWrap(True)
        contenido.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self._agregar(nombre, contenido)

    def abrir(self, guardar: Callable[[], bool] | None = None, accion: str = "Guardar") -> None:
        def enviar() -> None:
            if guardar is not None:
                try:
                    if not guardar():
                        return
                except (ValueError, TypeError, LookupError, PermissionError) as error:
                    self._error.setText(str(error))
                    self._error.show()
                    return
            self.accept()

        pie = QHBoxLayout()
        pie.addStretch()
        if guardar is not None:
            cancelar = boton("Cancelar")
            cancelar.clicked.connect(self.reject)
            pie.addWidget(cancelar)
        confirmar = boton(accion if guardar is not None else "Cerrar", "primario")
        confirmar.setDefault(True)
        confirmar.clicked.connect(enviar)
        pie.addWidget(confirmar)
        self._layout.addLayout(pie)
        self.adjustSize()
        self.resize(500, self.sizeHint().height())
        self.open()

    def _agregar(self, nombre: str, control: QWidget) -> QWidget:
        grupo = QWidget()
        layout = QVBoxLayout(grupo)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        titulo = etiqueta(nombre, "etiquetaCampo")
        titulo.setBuddy(control)
        control.setAccessibleName(nombre)
        layout.addWidget(titulo)
        layout.addWidget(control)
        self._campos.addWidget(grupo)
        return grupo


class _EstadoEnTabla(QStyledItemDelegate):
    def paint(self, pintor, opcion, indice) -> None:
        texto = indice.data()
        if texto not in _ESTADOS:
            super().paint(pintor, opcion, indice)
            return
        estilo = QStyleOptionViewItem(opcion)
        self.initStyleOption(estilo, indice)
        estilo.text = ""
        estilo.widget.style().drawControl(
            QStyle.ControlElement.CE_ItemViewItem, estilo, pintor, estilo.widget
        )
        fondo, tinta = _ESTADOS[texto]
        pintor.save()
        pintor.setRenderHint(QPainter.RenderHint.Antialiasing)
        fuente = QFont(estilo.font)
        fuente.setWeight(QFont.Weight.DemiBold)
        pintor.setFont(fuente)
        ancho = min(estilo.rect.width() - 13, pintor.fontMetrics().horizontalAdvance(texto) + 22)
        capsula = QRectF(estilo.rect.x() + 8, estilo.rect.center().y() - 11, ancho, 23)
        pintor.setPen(Qt.PenStyle.NoPen)
        pintor.setBrush(QColor(fondo))
        pintor.drawRoundedRect(capsula, 11, 11)
        pintor.setPen(QColor(tinta))
        pintor.drawText(capsula, Qt.AlignmentFlag.AlignCenter, texto)
        pintor.restore()


class Pagina(QWidget):
    def __init__(
        self,
        nombre: str,
        columnas: tuple[str, ...],
        simbolo: str,
        vacio: str,
        estados: tuple[int, ...] = (),
    ) -> None:
        super().__init__()
        self.setObjectName("pagina")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(18)
        self._cabecera = QHBoxLayout()
        self._cabecera.addWidget(etiqueta(nombre, "tituloPagina"))
        self._cabecera.addStretch()
        self._acciones = QHBoxLayout()
        self._acciones.setSpacing(8)
        self._cabecera.addLayout(self._acciones)
        layout.addLayout(self._cabecera)

        tarjeta = QFrame()
        tarjeta.setObjectName("tarjeta")
        contenido = QVBoxLayout(tarjeta)
        contenido.setContentsMargins(0, 0, 0, 0)
        contenido.setSpacing(0)
        self._vistas = QStackedWidget()
        contenido.addWidget(self._vistas, 1)

        self.tabla = QTableWidget(0, len(columnas))
        self.tabla.setHorizontalHeaderLabels(columnas)
        self.tabla.setAccessibleName(nombre)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setShowGrid(False)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.verticalHeader().hide()
        self.tabla.verticalHeader().setDefaultSectionSize(54)
        cabecera_tabla = self.tabla.horizontalHeader()
        cabecera_tabla.setDefaultAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        cabecera_tabla.setMinimumSectionSize(106)
        cabecera_tabla.setSectionResizeMode(cabecera_tabla.ResizeMode.Stretch)
        delegado = _EstadoEnTabla(self.tabla)
        for columna in estados:
            self.tabla.setItemDelegateForColumn(columna, delegado)
        self._vistas.addWidget(self.tabla)

        vacia = QWidget()
        centro = QVBoxLayout(vacia)
        centro.setSpacing(12)
        centro.addStretch()
        insignia = etiqueta("", "iconoVacio")
        insignia.setFixedSize(58, 58)
        insignia.setAlignment(Qt.AlignmentFlag.AlignCenter)
        insignia.setPixmap(icono(simbolo, "#326784", 27).pixmap(27, 27))
        centro.addWidget(insignia, alignment=Qt.AlignmentFlag.AlignHCenter)
        centro.addWidget(etiqueta(vacio, "tituloVacio"), alignment=Qt.AlignmentFlag.AlignHCenter)
        centro.addStretch()
        self._vistas.addWidget(vacia)

        self._contador = etiqueta("", "contador")
        contenido.addWidget(self._contador)
        layout.addWidget(tarjeta, 1)
        self._referencias: list[object] = []
        self._dependen_de_fila: list[QPushButton] = []
        self.tabla.itemSelectionChanged.connect(self._actualizar_botones)

    def accion(
        self,
        texto: str,
        simbolo: str,
        ejecutar: Callable,
        *,
        seleccion: bool = False,
        primaria: bool = False,
    ) -> None:
        control = boton(texto, "primario" if primaria else "secundario", simbolo)
        if seleccion:

            def actuar() -> None:
                filas = self.tabla.selectionModel().selectedRows()
                if filas:
                    ejecutar(self._referencias[filas[0].row()])

            control.clicked.connect(actuar)
            self._dependen_de_fila.append(control)
        else:
            control.clicked.connect(lambda: ejecutar())
        self._acciones.addWidget(control)
        self._actualizar_botones()

    def cargar(self, filas: list[tuple[object, tuple[str, ...]]]) -> None:
        self.tabla.clearSelection()
        self._referencias = [referencia for referencia, _ in filas]
        self.tabla.setRowCount(len(filas))
        for fila, (_, valores) in enumerate(filas):
            for columna, valor in enumerate(valores):
                elemento = QTableWidgetItem(valor)
                elemento.setToolTip(f"<p>{escape(valor)}</p>")
                self.tabla.setItem(fila, columna, elemento)
        self._vistas.setCurrentIndex(0 if filas else 1)
        cantidad = len(filas)
        self._contador.setText(f"{cantidad} {'registro' if cantidad == 1 else 'registros'}")
        self._actualizar_botones()

    def _actualizar_botones(self) -> None:
        seleccion = bool(self.tabla.selectionModel().selectedRows())
        for control in self._dependen_de_fila:
            control.setEnabled(seleccion)

    def resizeEvent(self, evento) -> None:
        direccion = (
            QBoxLayout.Direction.TopToBottom
            if self.width() < 650
            else QBoxLayout.Direction.LeftToRight
        )
        self._cabecera.setDirection(direccion)
        super().resizeEvent(evento)
