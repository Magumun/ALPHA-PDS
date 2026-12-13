class Piloto:
    def __init__(self, id: str, nombre: str, rango: str) -> None:
        if not all(isinstance(dato, str) for dato in (id, nombre, rango)):
            raise TypeError("El ID, el nombre y el rango deben ser cadenas de texto.")
        self._id = id
        self._nombre = nombre
        self._rango = rango

    @property
    def id(self) -> str:
        return self._id

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def rango(self) -> str:
        return self._rango


class Alumno(Piloto):
    """Piloto en formación."""


class Instructor(Piloto):
    """Piloto que instruye en un entrenamiento supervisado."""
