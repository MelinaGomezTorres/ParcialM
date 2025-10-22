from __future__ import annotations
from typing import Type

from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

from python_forestacion.constantes import (
    AGUA_MINIMA,
    CONSUMO_AGUA_POR_RIEGO,
)


class PlantacionService:
    """
    Servicio de alto nivel para operar sobre una Plantación:
      - plantar() usando Factory Method
      - regar() consumiendo agua y delegando absorción al Registry/Servicios (Strategy + Registry)
      - fumigar() (mensaje demostrativo)
    También se encarga de registrar handlers en el CultivoServiceRegistry (Singleton + Registry).
    """

    def __init__(self) -> None:
        self._registry = CultivoServiceRegistry()

        self._pino_service = PinoService()
        self._lechuga_service = LechugaService()
        self._olivo_service = OlivoService()
        self._zanahoria_service = ZanahoriaService()

        self._registrar_en_registry()


    def _registrar_en_registry(self) -> None:
        """
        Registra funciones de absorción y de 'mostrar_datos' por tipo concreto
        en el CultivoServiceRegistry. Evita usar isinstance() en tiempo de ejecución.
        """
        self._registry.registrar_absorber_handler(Pino, self._pino_service.absorver_agua)
        self._registry.registrar_absorber_handler(Lechuga, self._lechuga_service.absorver_agua)
        self._registry.registrar_absorber_handler(Olivo, self._olivo_service.absorver_agua)
        self._registry.registrar_absorber_handler(Zanahoria, self._zanahoria_service.absorver_agua)

        self._registry.registrar_mostrar_handler(Pino, self._pino_service.mostrar_datos)
        self._registry.registrar_mostrar_handler(Lechuga, self._lechuga_service.mostrar_datos)
        self._registry.registrar_mostrar_handler(Olivo, self._olivo_service.mostrar_datos)
        self._registry.registrar_mostrar_handler(Zanahoria, self._zanahoria_service.mostrar_datos)


    def plantar(self, plantacion: Plantacion, especie: str, cantidad: int) -> None:
        """
    Planta 'cantidad' de cultivos de la especie indicada dentro de la plantación.

    Comportamiento:
        - Verifica que la cantidad sea positiva.
        - Calcula la superficie total requerida.
        - Verifica que haya superficie suficiente en la plantación.
        - Crea e inserta cada cultivo usando CultivoFactory.

    Args:
        plantacion (Plantacion): Plantación donde se plantarán los cultivos.
        especie (str): Nombre de la especie a plantar.
        cantidad (int): Número de unidades a plantar.

    Raises:
        ValueError: Si la cantidad es <= 0 o si la superficie disponible es insuficiente.
        """
        if cantidad <= 0:
            raise ValueError("La cantidad a plantar debe ser mayor a cero.")

        muestra: Cultivo = CultivoFactory.crear_cultivo(especie)
        superficie_necesaria = muestra.get_superficie() * cantidad

        if superficie_necesaria > plantacion.get_superficie_disponible():
            raise ValueError(
                f"Superficie insuficiente: requiere {superficie_necesaria} m² y hay "
                f"{plantacion.get_superficie_disponible()} m²."
            )

        for _ in range(cantidad):
            cultivo = CultivoFactory.crear_cultivo(especie)
            plantacion.agregar_cultivo(cultivo)

        print(f"Plantados {cantidad} cultivos de tipo {especie}.")

    def regar(self, plantacion: Plantacion) -> None:
        """
        Riega toda la plantación:
          1) Verifica que haya al menos CONSUMO_AGUA_POR_RIEGO litros disponibles.
          2) Consume ese bloque de agua de la plantación.
          3) Cada cultivo absorbe según su Strategy a través del Registry.
          Args:
        plantacion (Plantacion): Plantación a regar.

        Raises:
        ValueError: Si no hay suficiente agua para regar.
        """
        agua_actual = plantacion.get_agua_disponible()
        if agua_actual < CONSUMO_AGUA_POR_RIEGO:
            raise ValueError(
                f"Agua insuficiente para regar. Disponible={agua_actual} L, "
                f"se requieren {CONSUMO_AGUA_POR_RIEGO} L."
            )

        plantacion.set_agua_disponible(agua_actual - CONSUMO_AGUA_POR_RIEGO)

        for cultivo in plantacion.get_cultivos():
            self._registry.absorber_agua(cultivo)

    def fumigar(self, plantacion: Plantacion, plaguicida: str) -> None:
        """
        Fumiga toda la plantación (efecto demostrativo).
        Args:
        plantacion (Plantacion): Plantación a fumigar.
        plaguicida (str): Nombre del plaguicida a aplicar.

        Efecto:
        Imprime mensaje demostrativo de fumigación.
        """
        print(f"Fumigando plantación '{plantacion.get_nombre()}' con: {plaguicida}")

    def mostrar_cultivo(self, cultivo) -> None:
        """
        Muestra los datos específicos del cultivo (Pino/Olivo/Lechuga/Zanahoria).
        Delegamos en CultivoServiceRegistry para evitar isinstance().
        Args:
        cultivo: Instancia de cultivo (Pino, Olivo, Lechuga, Zanahoria).
        """
        self._registry.mostrar_datos(cultivo)

    @staticmethod
    def superficie_ocupada(plantacion: Plantacion) -> float:
        """Devuelve la superficie total ocupada por los cultivos.
        Args:
        plantacion (Plantacion): Plantación a analizar.

        Returns:
        float: Superficie disponible (ya calculada por la entidad Plantacion).
        """
        return sum(c.get_superficie() for c in plantacion.get_cultivos())

    @staticmethod
    def superficie_disponible(plantacion: Plantacion) -> float:
        """Atajo a la disponible que ya calcula la entidad."""
        return plantacion.get_superficie_disponible()