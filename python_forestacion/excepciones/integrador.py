"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/excepciones
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/excepciones/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/6: agua_agotada_exception.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/excepciones/agua_agotada_exception.py
# ================================================================================

from __future__ import annotations
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_AGUA_AGOTADA


class AguaAgotadaException(ForestacionException):
    """
    Excepción que se lanza cuando no hay suficiente agua para regar un cultivo.

    Atributos:
        _disponible (int): Agua disponible en litros.
        _requerido (int): Agua requerida en litros.
    """


    def __init__(self, agua_disponible: int, requerido: int) -> None:
        tech = f"Agua disponible={agua_disponible}L, Requerido={requerido}L"
        super().__init__(MSG_AGUA_AGOTADA, tech)
        self._disponible = agua_disponible
        self._requerido = requerido

    def get_agua_disponible(self) -> int:
        """Devuelve el agua disponible en litros."""
        return self._disponible

    def get_agua_requerida(self) -> int:
        """Devuelve el agua requerida en litros."""
        return self._requerido

# ================================================================================
# ARCHIVO 3/6: forestacion_exception.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/excepciones/forestacion_exception.py
# ================================================================================

from __future__ import annotations
from typing import Optional


class ForestacionException(Exception):
    """
    Excepción base del dominio Forestación.

    Atributos:
        _user_message (str): Mensaje legible para el usuario.
        _technical_message (str): Mensaje técnico para desarrolladores/logs.
    """

    def __init__(
        self,
        user_message: str,
        technical_message: Optional[str] = None,
    ) -> None:
        super().__init__(technical_message or user_message)
        self._user_message = user_message
        self._technical_message = technical_message or user_message

    def get_user_message(self) -> str:
        """Devuelve el mensaje para mostrar al usuario."""
        return self._user_message

    def get_technical_message(self) -> str:
        """Devuelve el mensaje técnico para logs o debugging."""
        return self._technical_message

    def get_full_message(self) -> str:
        """Devuelve una combinación de mensaje de usuario y técnico."""
        return f"{self._user_message} | {self._technical_message}"

# ================================================================================
# ARCHIVO 4/6: mensajes_exception.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/excepciones/mensajes_exception.py
# ================================================================================

MSG_SUPERFICIE_INSUF = "Superficie insuficiente para plantar la cantidad solicitada."
"""Mensaje de error cuando la superficie disponible no alcanza para los cultivos solicitados."""

MSG_AGUA_AGOTADA = "Agua insuficiente para realizar el riego."
"""Mensaje de error cuando no hay agua suficiente para regar los cultivos."""

MSG_PERSISTENCIA_ERROR = "Ocurrió un error de persistencia de registros."
"""Mensaje de error general relacionado con fallos al guardar o leer registros."""

MSG_ARCHIVO_NO_ENCONTRADO = "Archivo de registro no encontrado."
"""Mensaje de error cuando un archivo esperado para la persistencia no se encuentra."""

MSG_PROPIETARIO_INVALIDO = "El nombre del propietario no puede ser nulo o vacío."
"""Mensaje de error cuando el nombre del propietario proporcionado es inválido (vacío o nulo)."""

# ================================================================================
# ARCHIVO 5/6: persistencia_exception.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/excepciones/persistencia_exception.py
# ================================================================================

from __future__ import annotations
from enum import Enum
from typing import Optional
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_PERSISTENCIA_ERROR


class TipoOperacion(Enum):
    """Tipos de operación sobre archivos para persistencia."""
    LECTURA = "LECTURA"
    ESCRITURA = "ESCRITURA"


class PersistenciaException(ForestacionException):
    """Excepción específica para errores de persistencia de archivos.

    Se lanza cuando ocurre un fallo durante la lectura o escritura de archivos.
    
    Atributos:
        _archivo: Nombre del archivo sobre el cual ocurrió el error.
        _operacion: Tipo de operación (LECTURA o ESCRITURA) que falló.
    """
    def __init__(
        self,
        nombre_archivo: str,
        tipo_operacion: TipoOperacion,
        detalle_tecnico: Optional[str] = None,
    ) -> None:
        """Inicializa la excepción de persistencia.

        Args:
            nombre_archivo: Nombre del archivo involucrado en el error.
            tipo_operacion: Tipo de operación que falló (LECTURA o ESCRITURA).
            detalle_tecnico: Información técnica opcional sobre el error.
        """

        tech = f"{tipo_operacion.value} -> {nombre_archivo}"
        if detalle_tecnico:
            tech = f"{tech} | {detalle_tecnico}"
        super().__init__(MSG_PERSISTENCIA_ERROR, tech)
        self._archivo = nombre_archivo
        self._operacion = tipo_operacion

    def get_nombre_archivo(self) -> str:
        """Devuelve el nombre del archivo involucrado en la excepción."""
        return self._archivo

    def get_tipo_operacion(self) -> TipoOperacion:
        """Devuelve el tipo de operación que falló (LECTURA o ESCRITURA)."""

        return self._operacion

# ================================================================================
# ARCHIVO 6/6: superficie_insuficiente_exception.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/excepciones/superficie_insuficiente_exception.py
# ================================================================================

from __future__ import annotations
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_SUPERFICIE_INSUF


class SuperficieInsuficienteException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente superficie disponible para plantar.

    Atributos:
        _requerida: Superficie requerida para realizar la plantación (en m²).
        _disponible: Superficie actualmente disponible en la plantación (en m²).
    """

    def __init__(self, requerida: float, disponible: float) -> None:
        """Inicializa la excepción con la superficie requerida y disponible.

        Args:
            requerida: La superficie que se necesita para plantar.
            disponible: La superficie que efectivamente está disponible.
        """
        tech = f"Requerida={requerida}m2, Disponible={disponible}m2"
        super().__init__(MSG_SUPERFICIE_INSUF, tech)
        self._requerida = requerida
        self._disponible = disponible

    def get_superficie_requerida(self) -> float:
        """Devuelve la superficie requerida para la plantación."""
        return self._requerida

    def get_superficie_disponible(self) -> float:
        """Devuelve la superficie actualmente disponible."""
        return self._disponible

