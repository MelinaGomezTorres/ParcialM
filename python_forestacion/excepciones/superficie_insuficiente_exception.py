from __future__ import annotations
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_SUPERFICIE_INSUF


class SuperficieInsuficienteException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente superficie disponible para plantar.

    Atributos:
        _requerida: Superficie requerida para realizar la plantación (en m²).
        _disponible: Superficie actualmente disponible en la plantación (en m²).
    """

    def __init__(self, requerida: float, disponible: float) -> None:
        """Inicializa la excepción con la superficie requerida y disponible.

        Args:
            requerida: La superficie que se necesita para plantar.
            disponible: La superficie que efectivamente está disponible.
        """
        tech = f"Requerida={requerida}m2, Disponible={disponible}m2"
        super().__init__(MSG_SUPERFICIE_INSUF, tech)
        self._requerida = requerida
        self._disponible = disponible

    def get_superficie_requerida(self) -> float:
        """Devuelve la superficie requerida para la plantación."""
        return self._requerida

    def get_superficie_disponible(self) -> float:
        """Devuelve la superficie actualmente disponible."""
        return self._disponible