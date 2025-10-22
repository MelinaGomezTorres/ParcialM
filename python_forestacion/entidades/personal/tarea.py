from __future__ import annotations

from datetime import date


class Tarea:
    """
    Representa una tarea programada para un trabajador o proceso.

    Atributos:
        _id (int): Identificador único de la tarea.
        _fecha_programada (date): Fecha en que debe realizarse la tarea.
        _descripcion (str): Descripción de la tarea.
        _completada (bool): Indica si la tarea fue completada.
    """

    def __init__(self, id_tarea: int, fecha_programada: date, descripcion: str):
        """
        Inicializa una tarea con sus atributos principales.

        Args:
            id_tarea (int): Identificador único de la tarea.
            fecha_programada (date): Fecha programada de ejecución.
            descripcion (str): Descripción breve de la tarea.
        """
        self._id = id_tarea
        self._fecha_programada = fecha_programada
        self._descripcion = descripcion
        self._completada = False

    def get_id(self) -> int:
        """Devuelve el identificador de la tarea."""
        return self._id

    def get_fecha_programada(self) -> date:
        """Devuelve la fecha programada de la tarea."""
        return self._fecha_programada

    def get_descripcion(self) -> str:
        """Devuelve la descripción de la tarea."""
        return self._descripcion

    def esta_completada(self) -> bool:
        """Indica si la tarea ya fue completada."""
        return self._completada

    def marcar_completada(self) -> None:
        """Marca la tarea como completada."""
        self._completada = True