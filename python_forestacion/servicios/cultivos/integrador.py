"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 8
"""

# ================================================================================
# ARCHIVO 1/8: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/8: arbol_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/arbol_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/8: cultivo_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/cultivo_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/8: cultivo_service_registry.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/cultivo_service_registry.py
# ================================================================================

from __future__ import annotations

from typing import Callable, Dict, Type

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoServiceRegistry:
    """
    Registro simple de servicios de cultivos.

    Este registro mapea tipos concretos de Cultivo a funciones proporcionadas
    por sus servicios específicos (p.ej., PinoService, LechugaService).

    Propósitos principales:
        - Absorber agua: llama al método correspondiente del servicio.
        - Mostrar datos: llama al método de visualización del servicio.
    
    Atributos:
        _absorber_agua_handlers: Dict[Type[Cultivo], Callable[[Cultivo], int]]
            Mapea un tipo de cultivo a la función que aplica la absorción de agua.
        _mostrar_datos_handlers: Dict[Type[Cultivo], Callable[[Cultivo], None]]
            Mapea un tipo de cultivo a la función que muestra sus datos.
    """

    def __init__(self) -> None:
        """Inicializa los diccionarios internos de handlers vacíos."""
        self._absorber_agua_handlers: Dict[Type[Cultivo], Callable[[Cultivo], int]] = {}
        self._mostrar_datos_handlers: Dict[Type[Cultivo], Callable[[Cultivo], None]] = {}

    def registrar_absorber_handler(
        self,
        tipo: Type[Cultivo],
        funcion: Callable[[Cultivo], int],
    ) -> None:
        """
        Registra el handler para absorber agua de un tipo de cultivo concreto.
        Parámetros:
            tipo: clase concreta de Cultivo.
            funcion: función que recibe un cultivo y devuelve los litros absorbidos.
        """
        self._absorber_agua_handlers[tipo] = funcion

    def registrar_mostrar_handler(
        self,
        tipo: Type[Cultivo],
        funcion: Callable[[Cultivo], None],
    ) -> None:
        """
        Registra el handler para mostrar datos de un tipo de cultivo concreto.
        Parámetros:
            tipo: clase concreta de Cultivo.
            funcion: función que recibe un cultivo y muestra su información.
        """
        self._mostrar_datos_handlers[tipo] = funcion

    def absorber_agua(self, cultivo: Cultivo) -> int:
        """
        Ejecuta el handler registrado para el tipo concreto del cultivo.
        Retorna los litros absorbidos (int).
        Parámetros:
            cultivo: instancia del cultivo a regar.
        Lanza:
            ValueError si no se registró un handler para el tipo de cultivo.
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo no registrado para absorber_agua: {tipo}")
        return self._absorber_agua_handlers[tipo](cultivo)

    def mostrar_datos(self, cultivo: Cultivo) -> None:
        """
        Ejecuta el handler de mostrado para el tipo concreto del cultivo.
        Parámetros:
            cultivo: instancia del cultivo a mostrar.

        Lanza:
            ValueError si no se registró un handler para el tipo de cultivo.
        """
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo no registrado para mostrar_datos: {tipo}")
        self._mostrar_datos_handlers[tipo](cultivo)

# ================================================================================
# ARCHIVO 5/8: lechuga_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/lechuga_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 6/8: olivo_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/olivo_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 7/8: pino_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/pino_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 8/8: zanahoria_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/zanahoria_service.py
# ================================================================================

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

