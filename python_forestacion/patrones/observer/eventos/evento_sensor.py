from dataclasses import dataclass
from datetime import datetime
from typing import Literal

@dataclass(frozen=True)
class EventoSensor:
    """Representa un evento generado por un sensor.

    Attributes:
        tipo (Literal["temp", "hum"]): Tipo de medición, ya sea temperatura ("temp") o humedad ("hum").
        valor (float): Valor medido por el sensor.
        timestamp (datetime): Momento exacto en que se generó el evento.
    """
    tipo: Literal["temp", "hum"]
    valor: float
    timestamp: datetime