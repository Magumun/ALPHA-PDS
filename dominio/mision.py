from abc import ABC, abstractmethod

from .aeronave import Aeronave
from .piloto import Alumno, Instructor


class Mision(ABC):
    @abstractmethod
    def __init__(self, alumno: Alumno, aeronave: Aeronave) -> None:
        self._validar_alumno(alumno)
        self._validar_aeronave(aeronave)
        self._alumno = alumno
        self._aeronave = aeronave

    @property
    def alumno(self) -> Alumno:
        return self._alumno

    @property
    def aeronave(self) -> Aeronave:
        return self._aeronave

    def modificar(
        self, *, alumno: Alumno | None = None, aeronave: Aeronave | None = None
    ) -> None:
        if alumno is not None:
            self._validar_alumno(alumno)
        if aeronave is not None and aeronave is not self._aeronave:
            self._validar_aeronave(aeronave)

        if alumno is not None:
            self._alumno = alumno
        if aeronave is not None:
            self._aeronave = aeronave

    @staticmethod
    def _validar_alumno(alumno: Alumno) -> None:
        if not isinstance(alumno, Alumno):
            raise TypeError("La misión requiere un Alumno.")

    @staticmethod
    def _validar_aeronave(aeronave: Aeronave) -> None:
        if not isinstance(aeronave, Aeronave):
            raise TypeError("La misión requiere una Aeronave.")
        if not aeronave.esta_disponible():
            raise ValueError("La aeronave que se va a asignar debe estar disponible.")


class EntrenamientoAutonomo(Mision):
    def __init__(self, alumno: Alumno, aeronave: Aeronave) -> None:
        super().__init__(alumno, aeronave)


class EntrenamientoSupervisado(Mision):
    def __init__(self, alumno: Alumno, aeronave: Aeronave, instructor: Instructor) -> None:
        self._validar_instructor(instructor)
        super().__init__(alumno, aeronave)
        self._instructor = instructor

    @property
    def instructor(self) -> Instructor:
        return self._instructor

    def modificar(
        self,
        *,
        alumno: Alumno | None = None,
        aeronave: Aeronave | None = None,
        instructor: Instructor | None = None,
    ) -> None:
        if instructor is not None:
            self._validar_instructor(instructor)
        super().modificar(alumno=alumno, aeronave=aeronave)
        if instructor is not None:
            self._instructor = instructor

    @staticmethod
    def _validar_instructor(instructor: Instructor) -> None:
        if not isinstance(instructor, Instructor):
            raise TypeError("El entrenamiento supervisado requiere un Instructor.")
