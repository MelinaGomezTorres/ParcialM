from __future__ import annotations
from datetime import date
from typing import Optional

from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.constantes import CRECIMIENTO_OLIVO_POR_RIEGO

class OlivoService(ArbolService):
    """
    Servicio especializado para el manejo de cultivos de Olivo.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia estacional.
        - Incrementa la altura del olivo tras cada riego, con crecimiento más lento que el Pino.
        - Permite mostrar información detallada del cultivo.

    Métodos:
        absorver_agua(cultivo: Olivo, fecha: Optional[date], 
                      temperatura: Optional[float], humedad: Optional[float]) -> int:
            Calcula y aplica la absorción de agua según la estrategia estacional,
            incrementando la altura del olivo en CRECIMIENTO_OLIVO_POR_RIEGO.

        mostrar_datos(cultivo: Olivo):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Altura del olivo.
                - Tipo de aceituna.
    """
    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción estacional.
        """
        super().__init__(AbsorcionSeasonalStrategy())

    def absorver_agua(self, cultivo: Olivo, fecha: Optional[date] = None,
                      temperatura: Optional[float] = None,
                      humedad: Optional[float] = None) -> int:
        """
        Hace que el olivo absorba agua según la estrategia estacional
        y crezca en altura.

        Parámetros:
            cultivo: instancia de Olivo a regar.
            fecha: fecha del riego (opcional).
            temperatura: temperatura ambiente (opcional).
            humedad: humedad ambiente (opcional).

        Retorna:
            Litros de agua absorbidos (int).
        """
        litros = super().absorver_agua(cultivo, fecha, temperatura, humedad)
        cultivo.set_altura(round(cultivo.get_altura() + CRECIMIENTO_OLIVO_POR_RIEGO, 2))
        return litros

    def mostrar_datos(self, cultivo: Olivo) -> None:
        """
        Muestra información detallada del cultivo en consola.

        Parámetros:
            cultivo: instancia de Olivo.
        """
        print("Cultivo: Olivo")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        print(f"Altura: {cultivo.get_altura()} m")
        print(f"Tipo de aceituna: {cultivo.get_tipo_aceituna().name.title()}")