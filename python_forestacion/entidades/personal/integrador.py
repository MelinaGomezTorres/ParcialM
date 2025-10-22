"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/entidades/personal
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/5: apto_medico.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/apto_medico.py
# ================================================================================

from __future__ import annotations

from datetime import date


class AptoMedico:
    """
    Representa el estado de aptitud médica de un trabajador.

    Atributos:
        _apto (bool): True si el trabajador está apto, False si no.
        _fecha_emision (date): Fecha de emisión del certificado.
        _observaciones (str | None): Comentarios adicionales sobre el apto.
    """
    def __init__(self, apto: bool, fecha_emision: date, observaciones: str | None = None):
        """
        Inicializa un certificado de aptitud médica.

        Args:
            apto (bool): Indica si el trabajador está apto.
            fecha_emision (date): Fecha de emisión del certificado.
            observaciones (str | None, opcional): Comentarios adicionales.
        """
        self._apto = apto
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones

    def esta_apto(self) -> bool:
        """Devuelve True si el trabajador está apto, False si no."""
        return self._apto

    def get_fecha_emision(self) -> date:
        """Devuelve la fecha de emisión del certificado."""
        return self._fecha_emision

    def get_observaciones(self) -> str | None:
        """Devuelve las observaciones del certificado, si existen."""
        return self._observaciones

# ================================================================================
# ARCHIVO 3/5: herramienta.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/herramienta.py
# ================================================================================

class Herramienta:
    """
    Representa una herramienta utilizada en el sistema de forestación.

    Atributos:
        _id (int): Identificador único de la herramienta.
        _nombre (str): Nombre de la herramienta.
        _certificado_hys (bool): Indica si la herramienta cuenta con certificado de higiene y seguridad.
    """
    def __init__(self, id_herramienta: int, nombre: str, certificado_hys: bool):
        """
        Inicializa una herramienta con sus atributos básicos.

        Args:
            id_herramienta (int): Identificador único de la herramienta.
            nombre (str): Nombre de la herramienta.
            certificado_hys (bool): True si cuenta con certificado de higiene y seguridad.
        """
        self._id = id_herramienta
        self._nombre = nombre
        self._certificado_hys = certificado_hys

    def get_id(self) -> int:
        """Devuelve el identificador de la herramienta."""
        return self._id

    def get_nombre(self) -> str:
        """Devuelve el nombre de la herramienta."""
        return self._nombre

    def tiene_certificado_hys(self) -> bool:
        """Indica si la herramienta cuenta con certificado de higiene y seguridad."""
        return self._certificado_hys

# ================================================================================
# ARCHIVO 4/5: tarea.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/tarea.py
# ================================================================================

from __future__ import annotations

from datetime import date


class Tarea:
    """
    Representa una tarea programada para un trabajador o proceso.

    Atributos:
        _id (int): Identificador único de la tarea.
        _fecha_programada (date): Fecha en que debe realizarse la tarea.
        _descripcion (str): Descripción de la tarea.
        _completada (bool): Indica si la tarea fue completada.
    """

    def __init__(self, id_tarea: int, fecha_programada: date, descripcion: str):
        """
        Inicializa una tarea con sus atributos principales.

        Args:
            id_tarea (int): Identificador único de la tarea.
            fecha_programada (date): Fecha programada de ejecución.
            descripcion (str): Descripción breve de la tarea.
        """
        self._id = id_tarea
        self._fecha_programada = fecha_programada
        self._descripcion = descripcion
        self._completada = False

    def get_id(self) -> int:
        """Devuelve el identificador de la tarea."""
        return self._id

    def get_fecha_programada(self) -> date:
        """Devuelve la fecha programada de la tarea."""
        return self._fecha_programada

    def get_descripcion(self) -> str:
        """Devuelve la descripción de la tarea."""
        return self._descripcion

    def esta_completada(self) -> bool:
        """Indica si la tarea ya fue completada."""
        return self._completada

    def marcar_completada(self) -> None:
        """Marca la tarea como completada."""
        self._completada = True

# ================================================================================
# ARCHIVO 5/5: trabajador.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/trabajador.py
# ================================================================================

from __future__ import annotations

from typing import List, Optional

from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea


class Trabajador:
    """
    Representa un trabajador del sistema de gestión forestal.

    Atributos:
        _dni (int): Documento nacional de identidad.
        _nombre (str): Nombre del trabajador.
        _tareas (List[Tarea]): Lista de tareas asignadas.
        _apto_medico (Optional[AptoMedico]): Certificado médico del trabajador.
    """
    def __init__(self, dni: int, nombre: str, tareas: List[Tarea] | None = None, apto_medico: Optional[AptoMedico] = None):
        """
        Inicializa un trabajador con sus datos y tareas opcionales.

        Args:
            dni (int): DNI del trabajador.
            nombre (str): Nombre completo del trabajador.
            tareas (List[Tarea] | None): Lista inicial de tareas (opcional).
            apto_medico (Optional[AptoMedico]): Certificado médico (opcional).
        """
        self._dni = dni
        self._nombre = nombre
        self._tareas: List[Tarea] = list(tareas) if tareas else []
        self._apto_medico = apto_medico

    def get_dni(self) -> int:
        """Devuelve el DNI del trabajador."""
        return self._dni

    def get_nombre(self) -> str:
        """Devuelve el nombre del trabajador."""
        return self._nombre

    def get_tareas(self) -> List[Tarea]:
        """
        Devuelve una copia de la lista de tareas asignadas.

        Nota:
            Se retorna una copia para evitar modificaciones externas (defensive copy).
        """
        return list(self._tareas)

    def set_tareas(self, tareas: List[Tarea]) -> None:
        """Reemplaza la lista de tareas con una nueva lista."""
        self._tareas = list(tareas)

    def get_apto_medico(self) -> Optional[AptoMedico]:
        """Devuelve el certificado médico del trabajador, si existe."""
        return self._apto_medico

    def set_apto_medico(self, apto: AptoMedico) -> None:
        """Asigna o reemplaza el certificado médico del trabajador."""
        self._apto_medico = apto

