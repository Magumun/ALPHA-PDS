from enum import Enum


class Actor(Enum):
    OPERACIONES = "Responsable de Operaciones"
    MANTENIMIENTO = "Responsable de Mantenimiento"
    PILOTO = "Piloto"


def exigir_permiso(actor: Actor, *permitidos: Actor) -> None:
    if actor not in permitidos:
        raise PermissionError("El actor no está autorizado para esta operación.")
