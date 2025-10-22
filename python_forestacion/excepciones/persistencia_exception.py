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