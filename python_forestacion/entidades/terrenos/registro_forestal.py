from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestal:
    """
    Registro que vincula una Tierra con su Plantación, Propietario y Avalúo.

    Atributos:
        _id_padron (int): Identificador único del padrón.
        _tierra (Tierra): Referencia a la tierra registrada.
        _plantacion (Plantacion): Referencia a la plantación asociada.
        _propietario (str): Nombre del propietario.
        _avaluo (float): Avalúo económico de la propiedad.
    """
    def __init__(self, id_padron: int, tierra: "Tierra", plantacion: "Plantacion", propietario: str, avaluo: float) -> None:
        if id_padron <= 0:
            raise ValueError("id_padron debe ser > 0")
        if avaluo <= 0:
            raise ValueError("avaluo debe ser > 0")
        self._id_padron = int(id_padron)
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = str(propietario)
        self._avaluo = float(avaluo)

    def get_id_padron(self) -> int:
        """Devuelve el identificador del padrón."""
        return int(self._id_padron)

    def get_tierra(self) -> "Tierra":
        """Devuelve la tierra asociada al registro."""
        return self._tierra

    def get_plantacion(self) -> "Plantacion":
        """Devuelve la plantación asociada al registro."""
        return self._plantacion

    def get_propietario(self) -> str:
        """Devuelve el nombre del propietario."""
        return str(self._propietario)

    def get_avaluo(self) -> float:
        """Devuelve el avalúo económico de la propiedad."""
        return float(self._avaluo)