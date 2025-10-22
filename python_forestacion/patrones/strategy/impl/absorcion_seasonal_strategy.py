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