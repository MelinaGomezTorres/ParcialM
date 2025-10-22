from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo):
    """
    Clase base que representa un árbol dentro del sistema de forestación.

    Hereda de:
        Cultivo: clase base para todos los tipos de cultivos.

    Atributos:
        _id_seq (int): contador interno para asignar IDs únicos.
        _id (int): identificador único del árbol.
        _altura (float): altura actual del árbol en metros.
    """

    _id_seq: int = 0

    @classmethod
    def _next_id(cls) -> int:
        cls._id_seq += 1
        return cls._id_seq
    
        """
        Genera el próximo ID único para un árbol.

        Returns:
            int: nuevo ID secuencial.
        """

    def __init__(self, agua: int, superficie: float, altura_inicial: float) -> None:
        super().__init__(agua=agua, superficie=superficie)
        if altura_inicial < 0:
            raise ValueError("altura debe ser >= 0")
        self._id = self._next_id()
        self._altura = float(altura_inicial)

        """
        Inicializa un objeto Arbol.

        Args:
            agua (int): cantidad de agua necesaria para el cultivo.
            superficie (float): superficie ocupada en m².
            altura_inicial (float): altura inicial del árbol en metros.

        Raises:
            ValueError: si la altura inicial es negativa.
        """

     
    def get_id(self) -> int:
        return int(self._id)
    """
        Devuelve el identificador único del árbol.

        Returns:
            int: ID del árbol.
    """

    def get_altura(self) -> float:
        return float(self._altura)
        """
        Devuelve la altura actual del árbol.

        Returns:
            float: altura en metros.
        """

    def set_altura(self, altura: float) -> None:
        if altura < 0:
            raise ValueError("altura debe ser >= 0")
        self._altura = float(altura)

        """
        Establece una nueva altura para el árbol.

        Args:
            altura (float): nueva altura en metros.

        Raises:
            ValueError: si la altura es negativa.
        """