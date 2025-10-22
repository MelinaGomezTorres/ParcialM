from __future__ import annotations

# Standard library
from datetime import date

# Local application
from python_forestacion.constantes import CRECIMIENTO_PINO_POR_RIEGO
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy,
)
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService


class PinoService(CultivoService):
    """
    Servicio especializado para el manejo de cultivos de Pino.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia estacional
          (mayor en verano, menor en invierno).
        - Al absorber agua, el Pino crece en altura según CRECIMIENTO_PINO_POR_RIEGO.
        - Permite mostrar información detallada del cultivo.

    Métodos:
        absorver_agua(cultivo: Pino) -> int:
            Calcula y aplica la absorción de agua, incrementando la altura del pino.
        
        mostrar_datos(cultivo: Pino):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Altura del pino.
                - Variedad del pino.
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción estacional.
        """
        self._estrategia = AbsorcionSeasonalStrategy()
        try:
            super().__init__(self._estrategia)
        except TypeError:
            pass

    def absorver_agua(self, cultivo: Pino) -> int:
        """
        Hace que el pino absorba agua según la estrategia estacional y
        crezca en altura.

        Parámetros:
            cultivo: instancia de Pino a regar.

        Retorna:
            Litros de agua absorbidos (int).
        """
        hoy = date.today()
        temperatura = 12.0
        humedad = 40.0

        litros = self._estrategia.calcular_absorcion(hoy, temperatura, humedad, cultivo)
        cultivo.set_agua(cultivo.get_agua() + litros)

        if hasattr(cultivo, "get_altura") and hasattr(cultivo, "set_altura"):
            cultivo.set_altura(cultivo.get_altura() + CRECIMIENTO_PINO_POR_RIEGO)

        return litros

    def mostrar_datos(self, cultivo: Pino) -> None:
        """
        Muestra datos específicos del Pino.
        Parámetros:
            cultivo: instancia de Pino.
        """
        print("Cultivo: Pino")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        if hasattr(cultivo, "get_altura"):
            print(f"Altura: {cultivo.get_altura():.2f} m")
        if hasattr(cultivo, "get_variedad"):
            print(f"Variedad: {cultivo.get_variedad()}")
        print()