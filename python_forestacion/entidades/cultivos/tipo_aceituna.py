from __future__ import annotations
from enum import Enum


class TipoAceituna(Enum):
    """
    Enumeración que representa los tipos de aceituna disponibles para un Olivo.

    Valores:
        ARBEQUINA: variedad Arbequina
        PICUAL: variedad Picual
        MANZANILLA: variedad Manzanilla
    """
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"