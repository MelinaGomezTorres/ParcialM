from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class Tierra:
    """
    Representa un terreno catastral con una plantación asociada.

    Atributos:
        _id_padron_catastral (int): Identificador único catastral.
        _superficie (float): Superficie del terreno en m².
        _domicilio (str): Dirección del terreno.
        _finca (Plantacion): Plantación asociada al terreno.
    """

    def __init__(self, id_padron_catastral: int, superficie: float, domicilio: str, finca: "Plantacion") -> None:
        if id_padron_catastral <= 0:
            raise ValueError("id_padron_catastral debe ser > 0")
        if superficie <= 0:
            raise ValueError("superficie debe ser > 0")
        self._id_padron_catastral = int(id_padron_catastral)
        self._superficie = float(superficie)
        self._domicilio = str(domicilio)
        self._finca = finca

    def get_id_padron_catastral(self) -> int:
        """Devuelve el id del padrón catastral."""
        return int(self._id_padron_catastral)

    def get_superficie(self) -> float:
        """Devuelve la superficie del terreno."""
        return float(self._superficie)

    def set_superficie(self, superficie: float) -> None:
        """Actualiza la superficie del terreno."""
        if superficie <= 0:
            raise ValueError("superficie debe ser > 0")
        self._superficie = float(superficie)

    def get_domicilio(self) -> str:
        """Devuelve el domicilio del terreno."""
        return str(self._domicilio)

    def set_domicilio(self, domicilio: str) -> None:
        """Actualiza el domicilio del terreno."""
        self._domicilio = str(domicilio)

    def get_finca(self) -> "Plantacion":
        """Devuelve la plantación asociada al terreno."""
        return self._finca

    def set_finca(self, finca: "Plantacion") -> None:
        """Actualiza la plantación asociada al terreno."""
        self._finca = finca