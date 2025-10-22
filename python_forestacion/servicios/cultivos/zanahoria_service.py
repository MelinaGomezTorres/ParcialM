from __future__ import annotations
from datetime import date
from typing import Optional

from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.constantes import ABSORCION_CONST_ZANAHORIA

class ZanahoriaService(CultivoService):
    """
    Servicio especializado para el manejo de cultivos de Zanahoria.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia constante.
        - Permite mostrar información detallada del cultivo.
        - Se asegura de que solo se manejen instancias de Zanahoria.

    Métodos:
        absorver_agua(cultivo, fecha=None, temperatura=None, humedad=None) -> int:
            Retorna los litros de agua absorbidos por la zanahoria según la estrategia constante.
        
        mostrar_datos(cultivo):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Si es baby carrot.
                - Si está en invernadero.
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción constante
        definida en ABSORCION_CONST_ZANAHORIA.
        """
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONST_ZANAHORIA))

    def absorver_agua(self, cultivo: Zanahoria, fecha: Optional[date] = None,
                      temperatura: Optional[float] = None,
                      humedad: Optional[float] = None) -> int:
        return super().absorver_agua(cultivo, fecha, temperatura, humedad)
    """
        Calcula la cantidad de agua absorbida por el cultivo.

        Parámetros:
            cultivo: instancia de Zanahoria.
            fecha: fecha opcional de la absorción (no usada en estrategia constante).
            temperatura: temperatura opcional (no usada).
            humedad: humedad opcional (no usada).

        Retorna:
            Litros de agua absorbidos (int).
        """

    def mostrar_datos(self, cultivo: Zanahoria) -> None:
        """
        Muestra información detallada del cultivo en consola.

        Parámetros:
            cultivo: instancia de Zanahoria.
        """
        print("Cultivo: Zanahoria")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        print(f"Es baby carrot: {cultivo.is_baby_carrot()}")
        print(f"Invernadero: {cultivo.is_invernadero()}")