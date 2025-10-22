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