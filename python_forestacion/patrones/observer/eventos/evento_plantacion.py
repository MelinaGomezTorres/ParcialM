from dataclasses import dataclass
from datetime import datetime
from typing import Literal

@dataclass(frozen=True)
class EventoPlantacion:
    accion: Literal["regar", "fumigar", "cosechar"]
    detalle: str
    timestamp: datetime

"""Representa un evento o acción realizada en una plantación.

    Attributes:
        accion (Literal["regar", "fumigar", "cosechar"]): Tipo de acción realizada.
        detalle (str): Información adicional o descripción del evento.
        timestamp (datetime): Momento exacto en que ocurrió el evento.
"""