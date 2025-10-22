from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Lechuga(Hortaliza):
    """
    Clase que representa una hortaliza específica: Lechuga.

    Hereda de:
        Hortaliza: incluye atributos comunes de hortalizas, como agua, superficie e invernadero.

    Atributos:
        _variedad (str): variedad de la lechuga.
    """

    def __init__(self, variedad: str) -> None:
        """
        Inicializa una nueva instancia de Lechuga con parámetros por defecto.

        Args:
            variedad (str): nombre de la variedad. Si no se proporciona, se usa 'Crespa'.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_LECHUGA),
            superficie=float(SUPERFICIE_LECHUGA),
            invernadero=True,
        )
        self._variedad = str(variedad or "Crespa")

    def get_variedad(self) -> str:
        """
        Obtiene la variedad de la lechuga.

        Returns:
            str: nombre de la variedad.
        """
        return str(self._variedad)

    def set_variedad(self, variedad: str) -> None:
        """
        Define la variedad de la lechuga.

        Args:
            variedad (str): nombre de la variedad a asignar.
        """
        self._variedad = str(variedad)