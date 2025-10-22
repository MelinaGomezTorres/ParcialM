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