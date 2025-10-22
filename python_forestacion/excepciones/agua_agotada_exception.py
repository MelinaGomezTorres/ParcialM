from __future__ import annotations
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_AGUA_AGOTADA


class AguaAgotadaException(ForestacionException):
    """
    Excepción que se lanza cuando no hay suficiente agua para regar un cultivo.

    Atributos:
        _disponible (int): Agua disponible en litros.
        _requerido (int): Agua requerida en litros.
    """


    def __init__(self, agua_disponible: int, requerido: int) -> None:
        tech = f"Agua disponible={agua_disponible}L, Requerido={requerido}L"
        super().__init__(MSG_AGUA_AGOTADA, tech)
        self._disponible = agua_disponible
        self._requerido = requerido

    def get_agua_disponible(self) -> int:
        """Devuelve el agua disponible en litros."""
        return self._disponible

    def get_agua_requerida(self) -> int:
        """Devuelve el agua requerida en litros."""
        return self._requerido