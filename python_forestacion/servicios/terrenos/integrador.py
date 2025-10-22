"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/plantacion_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/4: registro_forestal_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/registro_forestal_service.py
# ================================================================================

from __future__ import annotations

import os
import pickle
from typing import Optional

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.constantes import DIRECTORIO_DATA, EXTENSION_DATA
from python_forestacion.excepciones.persistencia_exception import PersistenciaException, TipoOperacion
from python_forestacion.excepciones.mensajes_exception import MSG_ARCHIVO_NO_ENCONTRADO


class RegistroForestalService:
    """Servicio para persistir y recuperar Registros Forestales.
    Funcionalidades principales:
        - persistir(): guardar en disco usando Pickle
        - leer_registro(): recuperar desde disco
        - mostrar_datos(): imprimir información legible del registro
    """

    def persistir(self, registro: RegistroForestal) -> None:
        """Guarda el registro en disco usando Pickle.
        Comportamiento:
        - Crea el directorio de datos si no existe.
        - Genera el nombre de archivo según propietario + extensión.
        - Serializa y guarda el objeto RegistroForestal.
        - Imprime confirmación de persistencia.

        Args:
        registro (RegistroForestal): Registro a persistir.

        Raises:
        PersistenciaException: Si ocurre un error durante la escritura.
        """
        try:
            if not os.path.exists(DIRECTORIO_DATA):
                os.makedirs(DIRECTORIO_DATA)

            archivo = os.path.join(DIRECTORIO_DATA, f"{registro.get_propietario()}{EXTENSION_DATA}")
            with open(archivo, "wb") as f:
                pickle.dump(registro, f)
            print(f"Registro de {registro.get_propietario()} persistido exitosamente en {archivo}")

        except Exception as e:
            raise PersistenciaException(archivo, TipoOperacion.ESCRITURA, str(e))


    @staticmethod
    def leer_registro(nombre_propietario: str) -> RegistroForestal:
        """
    Recupera un RegistroForestal desde disco.

    Comportamiento:
        - Construye la ruta del archivo según propietario + extensión.
        - Lanza excepción si el archivo no existe.
        - Deserializa el objeto usando Pickle.
        - Imprime confirmación de recuperación.

    Args:
        nombre_propietario (str): Nombre del propietario cuyo registro se desea recuperar.

    Returns:
        RegistroForestal: Registro cargado desde disco.

    Raises:
        PersistenciaException: Si el archivo no existe o hay error al leer.
    """
        archivo = os.path.join(DIRECTORIO_DATA, f"{nombre_propietario}{EXTENSION_DATA}")

        if not os.path.exists(archivo):
            raise PersistenciaException(archivo, TipoOperacion.LECTURA, MSG_ARCHIVO_NO_ENCONTRADO)

        try:
            with open(archivo, "rb") as f:
                registro = pickle.load(f)
            print(f"Registro de {nombre_propietario} recuperado exitosamente desde {archivo}")
            return registro
        except Exception as e:
            raise PersistenciaException(archivo, TipoOperacion.LECTURA, str(e))


    def mostrar_datos(self, registro: RegistroForestal) -> None:
        """Imprime el contenido del registro en formato legible.
        Args:
        registro (RegistroForestal): Registro a mostrar.
        """
        print("\nREGISTRO FORESTAL")
        print("=================")
        print(f"Padron:      {registro.get_id_padron()}")
        print(f"Propietario: {registro.get_propietario()}")
        print(f"Avaluo:      {registro.get_avaluo()}")
        print(f"Domicilio:   {registro.get_tierra().get_domicilio()}")
        print(f"Superficie:  {registro.get_tierra().get_superficie()}")

        plantacion = registro.get_plantacion()
        print(f"Cantidad de cultivos plantados: {len(plantacion.get_cultivos())}")
        print("Listado de Cultivos plantados")
        print("____________________________\n")

        for cultivo in plantacion.get_cultivos():
            tipo = type(cultivo).__name__
            print(f"Cultivo: {tipo}")
            print(f"Superficie: {cultivo.get_superficie()} m²")
            print(f"Agua almacenada: {cultivo.get_agua()} L\n")

# ================================================================================
# ARCHIVO 4/4: tierra_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/tierra_service.py
# ================================================================================

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class TierraService:
    """
    Servicio para crear instancias de Tierra junto con su Plantación asociada.

    Funcionalidad principal:
        - crear_tierra_con_plantacion(): crea la tierra y su plantación inicializada
    """
    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str,
    ) -> "Tierra":
        """
    Crea una Tierra y su Plantación asociada.

    Comportamiento:
        - Verifica que la superficie sea mayor a cero.
        - Inicializa una Plantación con:
            * nombre
            * superficie igual a la de la tierra
            * agua inicial definida por AGUA_INICIAL_PLANTACION
        - Devuelve la Tierra con la Plantación asociada.

    Args:
        id_padron_catastral (int): Identificador único catastral de la tierra.
        superficie (float): Superficie total de la tierra (m²), debe ser > 0.
        domicilio (str): Dirección de la tierra.
        nombre_plantacion (str): Nombre de la plantación a asociar.

    Returns:
        Tierra: Instancia de Tierra con su Plantación inicializada.

    Raises:
        ValueError: Si la superficie es menor o igual a cero.
    """
        from python_forestacion.entidades.terrenos.tierra import Tierra
        from python_forestacion.entidades.terrenos.plantacion import Plantacion
        from python_forestacion.constantes import AGUA_INICIAL_PLANTACION

        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")

        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie,
            agua=int(AGUA_INICIAL_PLANTACION),
        )
        return Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio,
            finca=plantacion,
        )

