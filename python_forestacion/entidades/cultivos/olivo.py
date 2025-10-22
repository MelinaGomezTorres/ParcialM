from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO,
)
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna


class Olivo(Arbol):
    """
    Clase que representa un árbol de tipo Olivo.

    Hereda de:
        Arbol: incluye atributos comunes de árboles como id, altura, agua y superficie.

    Atributos:
        _tipo_aceituna (TipoAceituna): tipo de aceituna que produce el olivo.
    """

    def __init__(self, tipo_aceituna: TipoAceituna) -> None:
        """
        Inicializa un nuevo Olivo con parámetros por defecto y un tipo de aceituna.

        Args:
            tipo_aceituna (TipoAceituna): tipo de aceituna que produce el árbol.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_OLIVO),
            superficie=float(SUPERFICIE_OLIVO),
            altura_inicial=0.5,
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """
        Obtiene el tipo de aceituna del olivo.

        Returns:
            TipoAceituna: tipo de aceituna asignado al árbol.
        """
        return self._tipo_aceituna

    def set_tipo_aceituna(self, tipo: TipoAceituna) -> None:
        """
        Define el tipo de aceituna del olivo.

        Args:
            tipo (TipoAceituna): nuevo tipo de aceituna a asignar.
        """
        self._tipo_aceituna = tipo