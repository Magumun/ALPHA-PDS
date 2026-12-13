from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from aplicacion.actor import Actor
from aplicacion.servicio_aeronaves import ServicioAeronaves
from aplicacion.servicio_incidencias import ServicioIncidencias
from aplicacion.servicio_misiones import ServicioMisiones
from aplicacion.servicio_pilotos import ServicioPilotos
from dominio.aeronave import Aeronave, EstadoAeronave
from dominio.incidencia import ClasificacionIncidencia, EstadoIncidencia, Incidencia
from dominio.mision import Mision
from dominio.piloto import Alumno, Instructor

from .bienvenida import NOMBRE_APLICACION, NOMBRE_COMPLETO, Bienvenida
from .componentes import Formulario, Pagina, Selector, boton, etiqueta
from .iconos import icono

_NAVEGACION = {
    "Aeronaves": "aeronaves",
    "Pilotos": "pilotos",
    "Misiones": "misiones",
    "Incidencias": "incidencias",
}


class VentanaSIGEA(QMainWindow):
    def __init__(
        self,
        aeronaves: ServicioAeronaves,
        pilotos: ServicioPilotos,
        misiones: ServicioMisiones,
        incidencias: ServicioIncidencias,
    ) -> None:
        super().__init__()
        self._aeronaves = aeronaves
        self._pilotos = pilotos
        self._misiones = misiones
        self._incidencias = incidencias
        self._actor: Actor | None = None
        self._formulario: Formulario | None = None
        self._paginas: dict[str, Pagina] = {}
        self._nav: dict[str, QPushButton] = {}
        self._compacta = False

        self.setWindowTitle(f"{NOMBRE_APLICACION} — {NOMBRE_COMPLETO}")
        self.setWindowIcon(icono("aeronaves", "#147a82"))
        self.setMinimumSize(720, 470)
        principal = QWidget()
        principal.setObjectName("superficie")
        layout = QHBoxLayout(principal)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._crear_barra_lateral())
        layout.addWidget(self._crear_espacio_de_trabajo(), 1)
        self._area = principal
        self._bienvenida = Bienvenida()
        self._bienvenida.perfil_elegido.connect(self._cambiar_actor)
        self._pantallas = QStackedWidget()
        self._pantallas.addWidget(self._bienvenida)
        self._pantallas.addWidget(self._area)
        self.setCentralWidget(self._pantallas)

        self._temporizador_mensaje = QTimer(self)
        self._temporizador_mensaje.setSingleShot(True)
        self._temporizador_mensaje.timeout.connect(self._mensaje.hide)
        self.resize(1240, 760)

    def _crear_barra_lateral(self) -> QWidget:
        self._barra = QFrame()
        self._barra.setObjectName("barraLateral")
        self._barra.setFixedWidth(228)
        columna = QVBoxLayout(self._barra)
        columna.setContentsMargins(16, 23, 16, 21)
        columna.setSpacing(8)

        cabecera = QHBoxLayout()
        cabecera.setSpacing(11)
        marca = etiqueta("", "iconoMarca")
        marca.setFixedSize(38, 38)
        marca.setPixmap(icono("aeronaves", "#e7ffff", 24).pixmap(24, 24))
        marca.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cabecera.addWidget(marca)
        self._marca = etiqueta(NOMBRE_APLICACION, "marca")
        cabecera.addWidget(self._marca)
        cabecera.addStretch()
        columna.addLayout(cabecera)
        columna.addSpacing(19)

        for nombre, simbolo in _NAVEGACION.items():
            elemento = QPushButton(nombre)
            elemento.setObjectName("navegacion")
            elemento.setCheckable(True)
            elemento.setToolTip(nombre)
            elemento.setAccessibleName(nombre)
            elemento.setCursor(Qt.CursorShape.PointingHandCursor)
            elemento.setIcon(icono(simbolo, "#c2d5ea"))
            elemento.setIconSize(QSize(20, 20))
            elemento.clicked.connect(lambda _marcada=False, destino=nombre: self._mostrar(destino))
            self._nav[nombre] = elemento
            columna.addWidget(elemento)
        columna.addStretch()
        self._nota_sesion = etiqueta("Datos en memoria", "notaSesion")
        self._nota_sesion.setToolTip("Los datos se descartan al cerrar la aplicación.")
        columna.addWidget(self._nota_sesion)
        return self._barra

    def _crear_espacio_de_trabajo(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("espacioTrabajo")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(31, 20, 31, 23)
        layout.setSpacing(20)

        cabecera = QHBoxLayout()
        cabecera.addWidget(etiqueta("Gestión del escuadrón", "contexto"))
        cabecera.addStretch()
        self._perfil_activo = etiqueta("", "perfilActivo")
        cabecera.addWidget(self._perfil_activo)
        self._volver = boton("Volver a perfiles", "volverPerfiles", "volver")
        self._volver.clicked.connect(self._volver_a_perfiles)
        cabecera.addWidget(self._volver)
        layout.addLayout(cabecera)

        self._secciones = QStackedWidget()
        layout.addWidget(self._secciones, 1)
        self._mensaje = etiqueta("", "mensaje")
        self._mensaje.setWordWrap(True)
        self._mensaje.hide()
        layout.addWidget(self._mensaje)
        return panel

    def resizeEvent(self, evento) -> None:
        compacta = evento.size().width() < 980
        if compacta != self._compacta:
            self._compacta = compacta
            self._barra.setFixedWidth(68 if compacta else 228)
            margen = 11 if compacta else 16
            self._barra.layout().setContentsMargins(margen, 23, margen, 21)
            self._marca.setVisible(not compacta)
            self._nota_sesion.setVisible(not compacta)
            for nombre, elemento in self._nav.items():
                elemento.setText("" if compacta else nombre)
        super().resizeEvent(evento)

    def _cambiar_actor(self, actor: Actor) -> None:
        self._actor = actor
        self._perfil_activo.setText(actor.value)
        self._montar_paginas()
        self._pantallas.setCurrentWidget(self._area)
        self._nav[next(iter(self._paginas))].setFocus(Qt.FocusReason.OtherFocusReason)

    def _volver_a_perfiles(self) -> None:
        actor_anterior = self._actor
        if self._formulario is not None:
            self._formulario.reject()
        self._actor = None
        self._perfil_activo.clear()
        self._mensaje.hide()
        self._pantallas.setCurrentWidget(self._bienvenida)
        self._vaciar_paginas()
        if actor_anterior is not None:
            self._bienvenida.enfocar_perfil(actor_anterior)

    def _vaciar_paginas(self) -> None:
        for pagina in self._paginas.values():
            self._secciones.removeWidget(pagina)
            pagina.deleteLater()
        self._paginas.clear()

    def _montar_paginas(self) -> None:
        self._vaciar_paginas()
        operaciones = self._actor is Actor.OPERACIONES
        if operaciones or self._actor is Actor.PILOTO:
            aeronaves = self._pagina("Aeronaves", ("Matrícula", "Modelo", "Estado"), (2,))
            pilotos = self._pagina("Pilotos", ("Nombre", "Rango", "Tipo"))
            misiones = self._pagina(
                "Misiones",
                ("Modalidad", "Alumno", "Instructor", "Aeronave", "Estado aeronave"),
                (4,),
            )
            if operaciones:
                aeronaves.accion("Retirar", "retirar", self._retirar_aeronave, seleccion=True)
                aeronaves.accion(
                    "Registrar aeronave", "crear", self._registrar_aeronave, primaria=True
                )
                pilotos.accion("Retirar", "retirar", self._retirar_piloto, seleccion=True)
                pilotos.accion("Registrar piloto", "crear", self._registrar_piloto, primaria=True)
            misiones.accion("Consultar", "consultar", self._consultar_mision, seleccion=True)
            if operaciones:
                misiones.accion(
                    "Modificar asignaciones", "editar", self._formulario_mision, seleccion=True
                )
                misiones.accion("Crear misión", "crear", self._formulario_mision, primaria=True)
        if operaciones or self._actor is Actor.MANTENIMIENTO:
            incidencias = self._pagina(
                "Incidencias",
                ("Aeronave", "Estado de aeronave", "Incidencia", "Clasificación"),
                (1, 2, 3),
            )
            incidencias.accion("Modificar", "editar", self._formulario_incidencia, seleccion=True)
            if self._actor is Actor.MANTENIMIENTO:
                incidencias.accion(
                    "Autorizar disponibilidad", "autorizar", self._autorizar_disponibilidad
                )
            incidencias.accion(
                "Registrar incidencia", "crear", self._formulario_incidencia, primaria=True
            )
        for nombre, control in self._nav.items():
            control.setVisible(nombre in self._paginas)
        self._mostrar(next(iter(self._paginas)))
        self._refrescar()

    def _pagina(
        self, nombre: str, columnas: tuple[str, ...], estados: tuple[int, ...] = ()
    ) -> Pagina:
        pagina = Pagina(
            nombre,
            columnas,
            _NAVEGACION[nombre],
            f"No hay {nombre.lower()} registradas"
            if nombre != "Pilotos"
            else "No hay pilotos registrados",
            estados,
        )
        self._paginas[nombre] = pagina
        self._secciones.addWidget(pagina)
        return pagina

    def _mostrar(self, nombre: str) -> None:
        if self._secciones.currentWidget() is not self._paginas[nombre]:
            self._mensaje.hide()
        self._secciones.setCurrentWidget(self._paginas[nombre])
        for destino, elemento in self._nav.items():
            elemento.setChecked(destino == nombre)
            elemento.setIcon(
                icono(_NAVEGACION[destino], "#ffffff" if destino == nombre else "#c2d5ea")
            )

    def _refrescar(self) -> None:
        if "Aeronaves" in self._paginas:
            self._paginas["Aeronaves"].cargar(
                [
                    (
                        aeronave.matricula,
                        (aeronave.matricula, aeronave.modelo, aeronave.estado.value),
                    )
                    for aeronave in self._aeronaves.listar(self._actor)
                ]
            )
            pilotos = (
                self._pilotos.opciones_para_operaciones(self._actor)
                if self._actor is Actor.OPERACIONES
                else [(None, datos) for datos in self._pilotos.listar(self._actor)]
            )
            self._paginas["Pilotos"].cargar(
                [
                    ((clave, datos["nombre"]), (datos["nombre"], datos["rango"], datos["tipo"]))
                    for clave, datos in pilotos
                ]
            )
            self._paginas["Misiones"].cargar(
                [
                    (
                        mision,
                        (
                            datos["tipo"],
                            datos["nombre_alumno"],
                            datos.get("nombre_instructor", "—"),
                            datos["matricula"],
                            datos["estado_aeronave"],
                        ),
                    )
                    for mision, datos in self._misiones.opciones(self._actor)
                ]
            )
        if "Incidencias" in self._paginas:
            self._paginas["Incidencias"].cargar(
                [
                    (
                        incidencia,
                        (
                            incidencia.aeronave.matricula,
                            incidencia.aeronave.estado.value,
                            incidencia.estado.value,
                            incidencia.clasificacion.value if incidencia.clasificacion else "—",
                        ),
                    )
                    for incidencia in self._incidencias.consultar(self._actor)
                ]
            )

    def _nuevo_formulario(
        self, titulo: str, simbolo: str, mensaje: str = "", detalle: str = ""
    ) -> Formulario:
        formulario = Formulario(self, titulo, simbolo, detalle)
        self._formulario = formulario

        def cerrar(resultado: int) -> None:
            self._formulario = None
            if resultado == Formulario.DialogCode.Accepted and mensaje:
                self._completar(mensaje)
            formulario.deleteLater()

        formulario.finished.connect(cerrar)
        return formulario

    def _completar(self, mensaje: str) -> None:
        self._refrescar()
        self._mensaje.setText(mensaje)
        self._mensaje.show()
        self._temporizador_mensaje.start(4500)

    @staticmethod
    def _texto(campo: QLineEdit, nombre: str) -> str:
        valor = campo.text()
        if not valor.strip():
            raise ValueError(f"Completa el campo {nombre}.")
        return valor

    def _confirmar(self, titulo: str, pregunta: str, padre: QWidget | None = None) -> bool:
        caja = QMessageBox(padre or self)
        caja.setWindowTitle(titulo)
        caja.setTextFormat(Qt.TextFormat.PlainText)
        caja.setText(pregunta)
        aceptar = caja.addButton("Confirmar", QMessageBox.ButtonRole.AcceptRole)
        cancelar = caja.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
        caja.setDefaultButton(cancelar)
        caja.exec()
        return caja.clickedButton() is aceptar

    def _registrar_aeronave(self) -> None:
        formulario = self._nuevo_formulario(
            "Registrar aeronave", "aeronaves", "Aeronave registrada."
        )
        matricula = formulario.campo("Matrícula")
        modelo = formulario.campo("Modelo")
        estado, _ = formulario.opciones(
            "Estado", [(valor.value, valor.value) for valor in EstadoAeronave]
        )

        def guardar() -> bool:
            aeronave = Aeronave(
                self._texto(matricula, "Matrícula"),
                self._texto(modelo, "Modelo"),
                EstadoAeronave(estado.requerido("Selecciona el estado de la aeronave.")),
            )
            self._aeronaves.registrar(self._actor, aeronave)
            return True

        formulario.abrir(guardar, "Registrar aeronave")

    def _retirar_aeronave(self, matricula: str) -> None:
        if self._confirmar("Retirar aeronave", f"¿Retirar la aeronave {matricula}?"):
            retirada = self._aeronaves.eliminar(self._actor, matricula)
            self._completar(
                "Aeronave retirada." if retirada else "La aeronave ya no está registrada."
            )

    def _registrar_piloto(self) -> None:
        formulario = self._nuevo_formulario("Registrar piloto", "pilotos", "Piloto registrado.")
        nombre = formulario.campo("Nombre")
        rango = formulario.campo("Rango")
        tipo, _ = formulario.opciones("Tipo", [("Alumno", "Alumno"), ("Instructor", "Instructor")])
        identificador = formulario.campo("ID del piloto", sensible=True)

        def guardar() -> bool:
            clase = (
                Alumno
                if tipo.requerido("Selecciona el tipo de piloto.") == "Alumno"
                else Instructor
            )
            piloto = clase(
                self._texto(identificador, "ID del piloto"),
                self._texto(nombre, "Nombre"),
                self._texto(rango, "Rango"),
            )
            self._pilotos.registrar(self._actor, piloto)
            return True

        formulario.abrir(guardar, "Registrar piloto")

    def _retirar_piloto(self, seleccion: tuple[str, str]) -> None:
        identificador, nombre = seleccion
        if self._confirmar("Retirar piloto", f"¿Retirar a {nombre}?"):
            retirado = self._pilotos.eliminar(self._actor, identificador)
            self._completar("Piloto retirado." if retirado else "El piloto ya no está registrado.")

    def _formulario_mision(self, mision: Mision | None = None) -> None:
        datos = self._misiones.consultar(self._actor, mision) if mision is not None else None
        if datos is None:
            formulario = self._nuevo_formulario("Crear misión", "misiones", "Misión creada.")
            modalidad, _ = formulario.opciones(
                "Modalidad", [("Autónomo", "Autónomo"), ("Supervisado", "Supervisado")]
            )
        else:
            formulario = self._nuevo_formulario(
                "Modificar asignaciones",
                "misiones",
                "Misión actualizada.",
                f"Entrenamiento {datos['tipo'].lower()}",
            )
            modalidad = None

        pilotos = self._pilotos.opciones_para_operaciones(self._actor)
        aeronaves = self._aeronaves.listar(self._actor)

        def opciones_pilotos(tipo: str, actual: str | None) -> list[tuple[str, str | None]]:
            opciones = []
            if actual is not None:
                opciones.append((f"Conservar · {actual}", None))
            opciones.extend(
                (f"{piloto['nombre']} · {piloto['rango']}", clave)
                for clave, piloto in pilotos
                if piloto["tipo"] == tipo
            )
            return opciones

        alumno, _ = formulario.opciones(
            "Alumno", opciones_pilotos("Alumno", datos["nombre_alumno"] if datos else None)
        )
        conservar = [(f"Conservar · {datos['matricula']}", None)] if datos else []
        aeronave, _ = formulario.opciones(
            "Aeronave",
            conservar
            + [
                (f"{item.matricula} · {item.modelo} · {item.estado.value}", item.matricula)
                for item in aeronaves
            ],
        )
        instructor, campo_instructor = formulario.opciones(
            "Instructor",
            opciones_pilotos("Instructor", datos.get("nombre_instructor") if datos else None),
        )

        def mostrar_instructor() -> None:
            tipo = datos["tipo"] if datos is not None else modalidad.valor()
            campo_instructor.setVisible(tipo == "Supervisado")

        if modalidad is not None:
            modalidad.currentIndexChanged.connect(mostrar_instructor)
        mostrar_instructor()

        def guardar() -> bool:
            if mision is not None:
                self._misiones.modificar(
                    self._actor,
                    mision,
                    id_alumno=alumno.valor(),
                    matricula=aeronave.valor(),
                    id_instructor=instructor.valor() if datos["tipo"] == "Supervisado" else None,
                )
            else:
                tipo = modalidad.requerido("Selecciona la modalidad.")
                id_alumno = alumno.requerido("Selecciona un alumno.")
                matricula = aeronave.requerido("Selecciona una aeronave.")
                if tipo == "Supervisado":
                    self._misiones.crear_supervisada(
                        self._actor,
                        id_alumno,
                        matricula,
                        instructor.requerido("Selecciona un instructor."),
                    )
                else:
                    self._misiones.crear_autonoma(self._actor, id_alumno, matricula)
            return True

        formulario.abrir(guardar, "Guardar cambios" if mision is not None else "Crear misión")

    def _consultar_mision(self, mision: Mision) -> None:
        datos = self._misiones.consultar(self._actor, mision)
        formulario = self._nuevo_formulario("Consultar misión", "misiones")
        formulario.dato("Modalidad", datos["tipo"])
        formulario.dato("Alumno", f"{datos['nombre_alumno']} · {datos['rango_alumno']}")
        if "nombre_instructor" in datos:
            formulario.dato(
                "Instructor", f"{datos['nombre_instructor']} · {datos['rango_instructor']}"
            )
        formulario.dato("Aeronave", f"{datos['matricula']} · {datos['modelo']}")
        formulario.dato("Estado de aeronave", datos["estado_aeronave"])
        formulario.abrir()

    def _formulario_incidencia(self, incidencia: Incidencia | None = None) -> None:
        if incidencia is None:
            formulario = self._nuevo_formulario(
                "Registrar incidencia", "incidencias", "Incidencia registrada."
            )
            aeronave = self._selector_matricula(formulario)
        else:
            formulario = self._nuevo_formulario(
                "Modificar incidencia",
                "incidencias",
                "Incidencia actualizada.",
                f"Aeronave {incidencia.aeronave.matricula}",
            )
            aeronave = None
        estado, _ = formulario.opciones(
            "Estado de incidencia",
            [(valor.value, valor.value) for valor in EstadoIncidencia],
            incidencia.estado.value if incidencia is not None else None,
        )
        clasificacion, campo_clasificacion = formulario.opciones(
            "Clasificación",
            [(valor.value, valor.value) for valor in ClasificacionIncidencia],
            incidencia.clasificacion.value
            if incidencia is not None and incidencia.clasificacion
            else None,
        )

        def mostrar_clasificacion() -> None:
            campo_clasificacion.setVisible(estado.valor() == EstadoIncidencia.ABIERTA.value)

        estado.currentIndexChanged.connect(mostrar_clasificacion)
        mostrar_clasificacion()

        def guardar() -> bool:
            nuevo_estado = EstadoIncidencia(
                estado.requerido("Selecciona el estado de la incidencia.")
            )
            valor = clasificacion.valor()
            nueva_clasificacion = (
                ClasificacionIncidencia(valor)
                if nuevo_estado is EstadoIncidencia.ABIERTA and valor is not None
                else None
            )
            if incidencia is None:
                self._incidencias.registrar(
                    self._actor,
                    aeronave.requerido("Selecciona una aeronave."),
                    nuevo_estado,
                    nueva_clasificacion,
                )
            else:
                self._incidencias.modificar(
                    self._actor, incidencia, estado=nuevo_estado, clasificacion=nueva_clasificacion
                )
            return True

        formulario.abrir(guardar, "Guardar cambios" if incidencia else "Registrar incidencia")

    def _selector_matricula(self, formulario: Formulario) -> Selector:
        selector, _ = formulario.opciones(
            "Aeronave",
            [
                (matricula, matricula)
                for matricula in self._incidencias.opciones_aeronaves(self._actor)
            ],
        )
        return selector

    def _autorizar_disponibilidad(self) -> None:
        formulario = self._nuevo_formulario(
            "Autorizar disponibilidad", "autorizar", "Disponibilidad autorizada."
        )
        aeronave = self._selector_matricula(formulario)

        def guardar() -> bool:
            matricula = aeronave.requerido("Selecciona una aeronave.")
            if not self._confirmar(
                "Confirmar autorización",
                f"¿Autorizar la disponibilidad de {matricula}?",
                formulario,
            ):
                return False
            self._incidencias.autorizar_disponibilidad(self._actor, matricula)
            return True

        formulario.abrir(guardar, "Autorizar")
