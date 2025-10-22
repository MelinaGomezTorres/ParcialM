from __future__ import annotations

from datetime import date

from python_forestacion.constantes import ABSORCION_CONST_LECHUGA
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy,
)
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService


class LechugaService(CultivoService):
    """
    Servicio especializado para el manejo de cultivos de Lechuga.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia constante (ABSORCION_CONST_LECHUGA litros por riego).
        - Permite mostrar información detallada del cultivo.

    Métodos:
        absorver_agua(cultivo: Lechuga) -> int:
            Calcula y aplica la absorción de agua según la estrategia constante,
            actualizando el agua almacenada en el cultivo.

        mostrar_datos(cultivo: Lechuga):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Variedad (si aplica).
                - Si está en invernadero (si aplica).
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción constante.
        """
        self._estrategia = AbsorcionConstanteStrategy(ABSORCION_CONST_LECHUGA)
        try:
            super().__init__(self._estrategia)
        except TypeError:
            pass

    def absorver_agua(self, cultivo: Lechuga) -> int:
        """
        Hace que la lechuga absorba agua según la estrategia constante.

        Parámetros:
            cultivo: instancia de Lechuga a regar.

        Retorna:
            Litros de agua absorbidos (int).
        """
        hoy = date.today()
        temperatura = 12.0
        humedad = 40.0

        litros = self._estrategia.calcular_absorcion(hoy, temperatura, humedad, cultivo)
        cultivo.set_agua(cultivo.get_agua() + litros)
        return litros

    def mostrar_datos(self, cultivo: Lechuga) -> None:
        """
        Muestra datos específicos de la Lechuga.
        Parámetros:
            cultivo: instancia de Lechuga.
        """
        print("Cultivo: Lechuga")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        if hasattr(cultivo, "get_variedad"):
            print(f"Variedad: {cultivo.get_variedad()}")
        if hasattr(cultivo, "is_invernadero"):
            print(f"Invernadero: {cultivo.is_invernadero()}")
        print()