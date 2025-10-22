"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: evento_plantacion.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos/evento_plantacion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/3: evento_sensor.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos/evento_sensor.py
# ================================================================================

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

