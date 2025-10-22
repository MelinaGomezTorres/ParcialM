from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date
from typing import Optional

class CultivoService(ABC):
    """
    Servicio base para cultivos agrícolas o forestales.

    Esta clase proporciona funcionalidad común para:
        - Aplicar la absorción de agua a un cultivo usando una estrategia inyectada.
        - Mostrar información básica del cultivo.

    La estrategia de absorción permite que cada tipo de cultivo
    defina su propio comportamiento (constante, estacional, etc.).

    Atributos:
        _estrategia_absorcion: instancia de una estrategia que implemente
            el cálculo de absorción de agua.
    """

    def __init__(self, estrategia_absorcion):
        """
        Inicializa el servicio con la estrategia de absorción proporcionada.

        Parámetros:
            estrategia_absorcion: objeto que implementa el método
                calcular_absorcion(fecha, temperatura, humedad, cultivo) -> int
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(
        self,
        cultivo,
        fecha: Optional[date] = None,
        temperatura: Optional[float] = None,
        humedad: Optional[float] = None,
    ) -> int:
        """
        Aplica la absorción de agua al cultivo según la estrategia inyectada.

        Parámetros:
            cultivo: instancia del cultivo a regar.
            fecha: fecha del riego (opcional, por defecto hoy).
            temperatura: temperatura ambiente (opcional, según estrategia).
            humedad: humedad ambiente (opcional, según estrategia).

        Retorna:
            Litros de agua absorbidos por el cultivo.
        """
        if fecha is None:
            fecha = date.today()

        litros = self._estrategia_absorcion.calcular_absorcion(
            fecha, temperatura, humedad, cultivo
        )
        cultivo.set_agua(cultivo.get_agua() + litros)
        return litros

    def mostrar_datos(self, cultivo) -> None:
        """
        Muestra información básica del cultivo.

        Parámetros:
            cultivo: instancia del cultivo a mostrar.

        Información mostrada:
            - Nombre del cultivo.
            - Superficie ocupada (m²).
            - Agua almacenada (L).
        """
        print(f"Cultivo: {type(cultivo).__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")