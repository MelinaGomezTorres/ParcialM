from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo):
    """
    Clase base que representa una hortaliza dentro del sistema de forestación.

    Hereda de:
        Cultivo: clase base con los atributos comunes (agua y superficie).

    Atributos:
        _invernadero (bool): indica si la hortaliza se cultiva en invernadero.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool) -> None:
        """
        Inicializa una nueva instancia de Hortaliza.

        Args:
            agua (int): cantidad de agua utilizada en litros.
            superficie (float): superficie ocupada en metros cuadrados.
            invernadero (bool): True si se cultiva en invernadero, False en campo abierto.
        """
        super().__init__(agua=agua, superficie=superficie)
        self._invernadero = bool(invernadero)

    def is_invernadero(self) -> bool:
        """
        Indica si la hortaliza se cultiva en invernadero.

        Returns:
            bool: True si es de invernadero, False si es de campo abierto.
        """
        return bool(self._invernadero)

    def set_invernadero(self, valor: bool) -> None:
        """
        Define si la hortaliza se cultiva en invernadero.

        Args:
            valor (bool): True para invernadero, False para campo abierto.
        """
        self._invernadero = bool(valor)