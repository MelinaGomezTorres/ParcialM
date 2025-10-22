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