from enum import Enum


class EstadoAeronave(Enum):
    DISPONIBLE = "Disponible"
    NO_DISPONIBLE = "No disponible"
    EN_MANTENIMIENTO = "En mantenimiento"


class Aeronave:
    def __init__(self, matricula: str, modelo: str, estado: EstadoAeronave) -> None:
        if not isinstance(matricula, str) or not isinstance(modelo, str):
            raise TypeError("La matrícula y el modelo deben ser cadenas de texto.")
        if not isinstance(estado, EstadoAeronave):
            raise TypeError("El estado debe ser un EstadoAeronave.")
        self._matricula = matricula
        self._modelo = modelo
        self._estado = estado

    @property
    def matricula(self) -> str:
        return self._matricula

    @property
    def modelo(self) -> str:
        return self._modelo

    @property
    def estado(self) -> EstadoAeronave:
        return self._estado

    def esta_disponible(self) -> bool:
        return self._estado is EstadoAeronave.DISPONIBLE

    def marcar_no_disponible(self) -> None:
        self._estado = EstadoAeronave.NO_DISPONIBLE

    def recuperar_disponibilidad(self) -> None:
        """Aplica la recuperación tras la validación del servicio de aplicación."""
        self._estado = EstadoAeronave.DISPONIBLE
