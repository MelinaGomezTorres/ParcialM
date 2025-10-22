from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.arbol import Arbol

class ArbolService(CultivoService):
    """
    Servicio base para árboles.

    Extiende CultivoService agregando lógica de crecimiento en altura
    después de absorber agua. Es un servicio abstracto que define un hook
    para determinar cuánto crece un árbol específico por cada riego.

    Uso:
        - Subclases deben sobrescribir `_delta_crecimiento_por_riego()` para
          definir el crecimiento particular de cada tipo de árbol.
    
    Métodos principales:
        absorver_agua(cultivo, fecha, temperatura, humedad)
            Aplica la absorción de agua usando la estrategia y luego aumenta
            la altura del árbol según el delta definido.
        
        _delta_crecimiento_por_riego()
            Hook que retorna la cantidad de metros que el árbol crece por riego.
            Por defecto retorna 0.0, debe sobrescribirse en subclases.
    """

    def absorver_agua(self, cultivo: "Arbol", fecha: date, temperatura: float, humedad: float) -> int:
        """
        Hace que el árbol absorba agua y crezca en altura.

        Parámetros:
            cultivo: instancia de Arbol a regar.
            fecha: fecha actual del riego.
            temperatura: temperatura del ambiente.
            humedad: humedad relativa del ambiente.

        Retorna:
            Cantidad de litros absorbidos por el árbol.

        Lógica:
            1. Llama a la estrategia de absorción base.
            2. Incrementa la altura del árbol usando `_delta_crecimiento_por_riego()`.
        """
        litros = super().absorver_agua(cultivo, fecha, temperatura, humedad)
        cultivo.set_altura(cultivo.get_altura() + self._delta_crecimiento_por_riego())
        return litros

    def _delta_crecimiento_por_riego(self) -> float:
        """
        Hook a sobrescribir por árbol concreto.

        Retorna:
            Cantidad de metros que el árbol crece tras un riego.
            Por defecto 0.0 (sin crecimiento).
        """
        return 0.0