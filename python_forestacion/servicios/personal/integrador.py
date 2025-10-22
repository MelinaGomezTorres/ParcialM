"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/servicios/personal
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/personal/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: trabajador_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/personal/trabajador_service.py
# ================================================================================

from __future__ import annotations

from datetime import date
from typing import List, Iterable

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.entidades.personal.tarea import Tarea


class TrabajadorService:
    """Service Layer para operaciones de personal."""

    @staticmethod
    def asignar_apto_medico(
        trabajador: Trabajador,
        apto: bool,
        fecha_emision: date,
        observaciones: str | None = None
    ) -> None:
        """
        Asigna/actualiza apto médico a un trabajador.

        Args:
            trabajador: Instancia de Trabajador.
            apto: True si está apto, False si no.
            fecha_emision: Fecha del certificado.
            observaciones: Notas del médico.
        """
        trabajador.set_apto_medico(AptoMedico(apto=apto, fecha_emision=fecha_emision, observaciones=observaciones))

    @staticmethod
    def trabajar(
        trabajador: Trabajador,
        fecha: date,
        util: Herramienta
    ) -> bool:
        """
        Ejecuta las tareas del día si el trabajador tiene apto médico.

        - Orden: ID descendente
        - Marca tareas del día como completadas
        - Imprime ejecución con la herramienta utilizada

        Returns:
            True si ejecutó tareas (tenía apto), False si no.
        """
        apto = trabajador.get_apto_medico()
        if apto is None or not apto.esta_apto():
            return False

        tareas_del_dia: List[Tarea] = [t for t in trabajador.get_tareas() if t.get_fecha_programada() == fecha]
        tareas_del_dia.sort(key=TrabajadorService._obtener_id_tarea, reverse=True)

        for t in tareas_del_dia:
            print(f"El trabajador {trabajador.get_nombre()} realizo la tarea {t.get_id()} {t.get_descripcion()} con herramienta: {util.get_nombre()}")
            t.marcar_completada()

        return True

    @staticmethod
    def _obtener_id_tarea(t: Tarea) -> int:
        """Método nombrado (evita lambda) para ordenar por ID."""
        return t.get_id()
    """
    Retorna el ID de una tarea para permitir ordenar por este atributo.

    Args:
        t (Tarea): La tarea de la que se obtiene el ID.

    Returns:
        int: ID de la tarea.
    """

