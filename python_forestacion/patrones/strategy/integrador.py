"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: absorcion_agua_strategy.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/absorcion_agua_strategy.py
# ================================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionAguaStrategy(ABC):
    """Interfaz Strategy para calcular la absorción de agua de un cultivo.

    Esta clase define el contrato que deben cumplir las estrategias de cálculo de
    absorción de agua, permitiendo variar la lógica según tipo de cultivo, condiciones
    climáticas u otras reglas específicas.

    Método obligatorio:
        - calcular_absorcion: retorna la cantidad de litros que absorbe un cultivo
          bajo determinadas condiciones ambientales.
    """

    @abstractmethod
    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo: "Cultivo",
    ) -> int:
        """
        Retorna cuanta agua (L) absorbe el cultivo bajo las condiciones indicadas.
        """
        raise NotImplementedError

