from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Zanahoria(Hortaliza):
    """
    Hortaliza Zanahoria.

    Atributos:
        _baby_carrot (bool): Indica si es tipo "baby carrot".
    """

    def __init__(self, baby_carrot: bool) -> None:
        """
        Inicializa una Zanahoria con valores de agua, superficie e invernadero.

        Args:
            baby_carrot (bool): True si es baby carrot, False si no.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_ZANAHORIA),
            superficie=float(SUPERFICIE_ZANAHORIA),
            invernadero=False,
        )
        self._baby_carrot = bool(baby_carrot)

    def is_baby_carrot(self) -> bool:
        """Devuelve True si es baby carrot, False si no."""
        return bool(self._baby_carrot)

    def set_baby_carrot(self, valor: bool) -> None:
        """Establece si la zanahoria es baby carrot."""
        self._baby_carrot = bool(valor)