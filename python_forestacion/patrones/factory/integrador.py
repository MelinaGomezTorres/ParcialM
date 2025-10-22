"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/patrones/factory
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/factory/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: cultivo_factory.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/factory/cultivo_factory.py
# ================================================================================

from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo

class CultivoFactory:
    """Fábrica de instancias de Cultivo.

    Permite crear cultivos específicos sin necesidad de instanciarlos directamente.
    Proporciona un método centralizado `crear_cultivo` que recibe el nombre de la especie
    y devuelve el objeto correspondiente.
    """
    @staticmethod
    def crear_cultivo(especie: str) -> Cultivo:
        """Crea un cultivo según la especie indicada.

        Args:
            especie (str): Nombre de la especie a crear. Valores válidos: "Pino", "Lechuga",
                           "Olivo", "Zanahoria".

        Raises:
            ValueError: Si la especie no está registrada en la fábrica.

        Returns:
            Cultivo: Instancia del cultivo correspondiente.
        """
        factories = {
            "Pino": CultivoFactory._crear_pino,
            "Lechuga": CultivoFactory._crear_lechuga,
            "Olivo": CultivoFactory._crear_olivo,
            "Zanahoria": CultivoFactory._crear_zanahoria,
        }
        if especie not in factories:
            raise ValueError(f"Especie desconocida: {especie}")
        return factories[especie]()

    @staticmethod
    def _crear_pino() -> "Pino":
        """Crea un Pino con valores por defecto."""
        from python_forestacion.entidades.cultivos.pino import Pino
        return Pino(variedad="Parana")

    @staticmethod
    def _crear_lechuga() -> "Lechuga":
        """Crea una Lechuga con valores por defecto."""
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        return Lechuga(variedad="Mantecosa")

    @staticmethod
    def _crear_olivo() -> "Olivo":
        """Crea un Olivo con tipo de aceituna por defecto (Arbequina)."""
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
        return Olivo(tipo_aceituna=TipoAceituna.ARBEQUINA)

    @staticmethod
    def _crear_zanahoria() -> "Zanahoria":
        """Crea una Zanahoria con baby_carrot=False por defecto."""
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria(baby_carrot=False)

