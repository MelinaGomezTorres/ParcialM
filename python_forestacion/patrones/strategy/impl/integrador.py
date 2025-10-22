"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: absorcion_constante_strategy.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl/absorcion_constante_strategy.py
# ================================================================================

from __future__ import annotations
from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy


class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """Estrategia constante: siempre la misma absorcion en litros."""

    def __init__(self, cantidad_constante: int) -> None:
        """
        Inicializa la estrategia con un valor fijo de absorción.

        Args:
            cantidad_constante (int): Litros constantes que absorbe el cultivo.

        Raises:
            ValueError: Si la cantidad_constante es negativa.
        """
        if int(cantidad_constante) < 0:
            raise ValueError("cantidad_constante debe ser >= 0")
        self._cantidad = int(cantidad_constante)

    def calcular_absorcion(
        self, fecha: date, temperatura: float, humedad: float, cultivo: "Cultivo"
    ) -> int:
        """
        Retorna la cantidad constante de agua absorbida.

        Args:
            fecha (date): Fecha del cálculo (no utilizada en esta estrategia).
            temperatura (float): Temperatura ambiente (no utilizada).
            humedad (float): Humedad relativa (no utilizada).
            cultivo (Cultivo): Cultivo evaluado (no utilizada).

        Returns:
            int: Litros de agua absorbidos (constante).
        """
        return self._cantidad

# ================================================================================
# ARCHIVO 3/3: absorcion_seasonal_strategy.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl/absorcion_seasonal_strategy.py
# ================================================================================

from __future__ import annotations
from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy
from python_forestacion.constantes import (
    MES_INICIO_VERANO,
    MES_FIN_VERANO,
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO,
)


class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """Estrategia de absorción de agua basada en la estación del año.

    Esta estrategia aumenta la absorción de agua durante los meses de verano
    y reduce la absorción durante los meses de invierno.

    Detalles:
        - Verano: meses comprendidos entre MES_INICIO_VERANO y MES_FIN_VERANO.
        - Invierno: cualquier otro mes.

    Ejemplo de uso:
        estrategia = AbsorcionSeasonalStrategy()
        litros = estrategia.calcular_absorcion(fecha, temperatura, humedad, cultivo)
    """
    def calcular_absorcion(
        self, fecha: date, temperatura: float, humedad: float, cultivo: "Cultivo"
    ) -> int:
        """
        Calcula la cantidad de agua (L) absorbida por un cultivo según la estación.

        Args:
            fecha (date): Fecha del cálculo.
            temperatura (float): Temperatura ambiente (no utilizada en esta estrategia).
            humedad (float): Humedad relativa (no utilizada en esta estrategia).
            cultivo (Cultivo): Cultivo evaluado (no utilizada en esta estrategia).

        Returns:
            int: Litros de agua absorbidos, mayor en verano, menor en invierno.
        """
        mes = fecha.month
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return int(ABSORCION_SEASONAL_VERANO)
        return int(ABSORCION_SEASONAL_INVIERNO)

