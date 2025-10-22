from __future__ import annotations
from abc import ABC, abstractmethod


class Cultivo(ABC):
    """
    Clase base abstracta para todos los cultivos del sistema.

    Contiene los datos comunes a cualquier tipo de cultivo, como la cantidad
    de agua utilizada y la superficie ocupada.

    Atributos:
        _agua (int): cantidad de agua en litros.
        _superficie (float): superficie ocupada en metros cuadrados.
    """

    def __init__(self, agua: int, superficie: float) -> None:
        """
        Inicializa un nuevo cultivo con sus valores de agua y superficie.

        Args:
            agua (int): cantidad de agua utilizada en litros.
            superficie (float): superficie ocupada en metros cuadrados.

        Raises:
            ValueError: si el agua es negativa o la superficie no es mayor a cero.
        """
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._agua = int(agua)
        self._superficie = float(superficie)

    def get_agua(self) -> int:
        """
        Devuelve la cantidad de agua utilizada por el cultivo.

        Returns:
            int: cantidad de agua en litros.
        """
        return int(self._agua)

    def set_agua(self, litros: int) -> None:
        """
        Establece una nueva cantidad de agua utilizada por el cultivo.

        Args:
            litros (int): nueva cantidad de agua en litros.

        Raises:
            ValueError: si el valor es negativo.
        """
        if litros < 0:
            raise ValueError("agua no puede ser negativa")
        self._agua = int(litros)

    def get_superficie(self) -> float:
        """
        Devuelve la superficie ocupada por el cultivo.

        Returns:
            float: superficie en metros cuadrados.
        """
        return float(self._superficie)