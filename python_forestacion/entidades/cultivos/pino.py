from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    SUPERFICIE_PINO,
    ALTURA_INICIAL_ARBOL,
)
from python_forestacion.entidades.cultivos.arbol import Arbol


class Pino(Arbol):
    """
    Clase que representa un árbol de tipo Pino.

    Hereda de:
        Arbol: incluye atributos comunes de árboles como id, altura, agua y superficie.

    Atributos:
        _variedad (str): variedad específica del pino.
    """

    def __init__(self, variedad: str) -> None:
        """
        Inicializa un nuevo Pino con parámetros por defecto y una variedad específica.

        Args:
            variedad (str): nombre de la variedad del pino. Por defecto "Parana" si no se proporciona.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_PINO),
            superficie=float(SUPERFICIE_PINO),
            altura_inicial=float(ALTURA_INICIAL_ARBOL),
        )
        self._variedad = str(variedad or "Parana")

    def get_variedad(self) -> str:
        """
        Obtiene la variedad del pino.

        Returns:
            str: variedad asignada al árbol.
        """
        return str(self._variedad)

    def set_variedad(self, variedad: str) -> None:
        """
        Define la variedad del pino.

        Args:
            variedad (str): nueva variedad a asignar al árbol.
        """
        self._variedad = str(variedad)