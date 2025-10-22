"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 9
"""

# ================================================================================
# ARCHIVO 1/9: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/9: arbol.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/arbol.py
# ================================================================================

from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo):
    """
    Clase base que representa un árbol dentro del sistema de forestación.

    Hereda de:
        Cultivo: clase base para todos los tipos de cultivos.

    Atributos:
        _id_seq (int): contador interno para asignar IDs únicos.
        _id (int): identificador único del árbol.
        _altura (float): altura actual del árbol en metros.
    """

    _id_seq: int = 0

    @classmethod
    def _next_id(cls) -> int:
        cls._id_seq += 1
        return cls._id_seq
    
        """
        Genera el próximo ID único para un árbol.

        Returns:
            int: nuevo ID secuencial.
        """

    def __init__(self, agua: int, superficie: float, altura_inicial: float) -> None:
        super().__init__(agua=agua, superficie=superficie)
        if altura_inicial < 0:
            raise ValueError("altura debe ser >= 0")
        self._id = self._next_id()
        self._altura = float(altura_inicial)

        """
        Inicializa un objeto Arbol.

        Args:
            agua (int): cantidad de agua necesaria para el cultivo.
            superficie (float): superficie ocupada en m².
            altura_inicial (float): altura inicial del árbol en metros.

        Raises:
            ValueError: si la altura inicial es negativa.
        """

     
    def get_id(self) -> int:
        return int(self._id)
    """
        Devuelve el identificador único del árbol.

        Returns:
            int: ID del árbol.
    """

    def get_altura(self) -> float:
        return float(self._altura)
        """
        Devuelve la altura actual del árbol.

        Returns:
            float: altura en metros.
        """

    def set_altura(self, altura: float) -> None:
        if altura < 0:
            raise ValueError("altura debe ser >= 0")
        self._altura = float(altura)

        """
        Establece una nueva altura para el árbol.

        Args:
            altura (float): nueva altura en metros.

        Raises:
            ValueError: si la altura es negativa.
        """

# ================================================================================
# ARCHIVO 3/9: cultivo.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/cultivo.py
# ================================================================================

from __future__ import annotations
from abc import ABC, abstractmethod


class Cultivo(ABC):
    """
    Clase base abstracta para todos los cultivos del sistema.

    Contiene los datos comunes a cualquier tipo de cultivo, como la cantidad
    de agua utilizada y la superficie ocupada.

    Atributos:
        _agua (int): cantidad de agua en litros.
        _superficie (float): superficie ocupada en metros cuadrados.
    """

    def __init__(self, agua: int, superficie: float) -> None:
        """
        Inicializa un nuevo cultivo con sus valores de agua y superficie.

        Args:
            agua (int): cantidad de agua utilizada en litros.
            superficie (float): superficie ocupada en metros cuadrados.

        Raises:
            ValueError: si el agua es negativa o la superficie no es mayor a cero.
        """
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._agua = int(agua)
        self._superficie = float(superficie)

    def get_agua(self) -> int:
        """
        Devuelve la cantidad de agua utilizada por el cultivo.

        Returns:
            int: cantidad de agua en litros.
        """
        return int(self._agua)

    def set_agua(self, litros: int) -> None:
        """
        Establece una nueva cantidad de agua utilizada por el cultivo.

        Args:
            litros (int): nueva cantidad de agua en litros.

        Raises:
            ValueError: si el valor es negativo.
        """
        if litros < 0:
            raise ValueError("agua no puede ser negativa")
        self._agua = int(litros)

    def get_superficie(self) -> float:
        """
        Devuelve la superficie ocupada por el cultivo.

        Returns:
            float: superficie en metros cuadrados.
        """
        return float(self._superficie)

# ================================================================================
# ARCHIVO 4/9: hortaliza.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/hortaliza.py
# ================================================================================

from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo):
    """
    Clase base que representa una hortaliza dentro del sistema de forestación.

    Hereda de:
        Cultivo: clase base con los atributos comunes (agua y superficie).

    Atributos:
        _invernadero (bool): indica si la hortaliza se cultiva en invernadero.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool) -> None:
        """
        Inicializa una nueva instancia de Hortaliza.

        Args:
            agua (int): cantidad de agua utilizada en litros.
            superficie (float): superficie ocupada en metros cuadrados.
            invernadero (bool): True si se cultiva en invernadero, False en campo abierto.
        """
        super().__init__(agua=agua, superficie=superficie)
        self._invernadero = bool(invernadero)

    def is_invernadero(self) -> bool:
        """
        Indica si la hortaliza se cultiva en invernadero.

        Returns:
            bool: True si es de invernadero, False si es de campo abierto.
        """
        return bool(self._invernadero)

    def set_invernadero(self, valor: bool) -> None:
        """
        Define si la hortaliza se cultiva en invernadero.

        Args:
            valor (bool): True para invernadero, False para campo abierto.
        """
        self._invernadero = bool(valor)

# ================================================================================
# ARCHIVO 5/9: lechuga.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/lechuga.py
# ================================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Lechuga(Hortaliza):
    """
    Clase que representa una hortaliza específica: Lechuga.

    Hereda de:
        Hortaliza: incluye atributos comunes de hortalizas, como agua, superficie e invernadero.

    Atributos:
        _variedad (str): variedad de la lechuga.
    """

    def __init__(self, variedad: str) -> None:
        """
        Inicializa una nueva instancia de Lechuga con parámetros por defecto.

        Args:
            variedad (str): nombre de la variedad. Si no se proporciona, se usa 'Crespa'.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_LECHUGA),
            superficie=float(SUPERFICIE_LECHUGA),
            invernadero=True,
        )
        self._variedad = str(variedad or "Crespa")

    def get_variedad(self) -> str:
        """
        Obtiene la variedad de la lechuga.

        Returns:
            str: nombre de la variedad.
        """
        return str(self._variedad)

    def set_variedad(self, variedad: str) -> None:
        """
        Define la variedad de la lechuga.

        Args:
            variedad (str): nombre de la variedad a asignar.
        """
        self._variedad = str(variedad)

# ================================================================================
# ARCHIVO 6/9: olivo.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/olivo.py
# ================================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO,
)
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna


class Olivo(Arbol):
    """
    Clase que representa un árbol de tipo Olivo.

    Hereda de:
        Arbol: incluye atributos comunes de árboles como id, altura, agua y superficie.

    Atributos:
        _tipo_aceituna (TipoAceituna): tipo de aceituna que produce el olivo.
    """

    def __init__(self, tipo_aceituna: TipoAceituna) -> None:
        """
        Inicializa un nuevo Olivo con parámetros por defecto y un tipo de aceituna.

        Args:
            tipo_aceituna (TipoAceituna): tipo de aceituna que produce el árbol.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_OLIVO),
            superficie=float(SUPERFICIE_OLIVO),
            altura_inicial=0.5,
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """
        Obtiene el tipo de aceituna del olivo.

        Returns:
            TipoAceituna: tipo de aceituna asignado al árbol.
        """
        return self._tipo_aceituna

    def set_tipo_aceituna(self, tipo: TipoAceituna) -> None:
        """
        Define el tipo de aceituna del olivo.

        Args:
            tipo (TipoAceituna): nuevo tipo de aceituna a asignar.
        """
        self._tipo_aceituna = tipo

# ================================================================================
# ARCHIVO 7/9: pino.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/pino.py
# ================================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    SUPERFICIE_PINO,
    ALTURA_INICIAL_ARBOL,
)
from python_forestacion.entidades.cultivos.arbol import Arbol


class Pino(Arbol):
    """
    Clase que representa un árbol de tipo Pino.

    Hereda de:
        Arbol: incluye atributos comunes de árboles como id, altura, agua y superficie.

    Atributos:
        _variedad (str): variedad específica del pino.
    """

    def __init__(self, variedad: str) -> None:
        """
        Inicializa un nuevo Pino con parámetros por defecto y una variedad específica.

        Args:
            variedad (str): nombre de la variedad del pino. Por defecto "Parana" si no se proporciona.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_PINO),
            superficie=float(SUPERFICIE_PINO),
            altura_inicial=float(ALTURA_INICIAL_ARBOL),
        )
        self._variedad = str(variedad or "Parana")

    def get_variedad(self) -> str:
        """
        Obtiene la variedad del pino.

        Returns:
            str: variedad asignada al árbol.
        """
        return str(self._variedad)

    def set_variedad(self, variedad: str) -> None:
        """
        Define la variedad del pino.

        Args:
            variedad (str): nueva variedad a asignar al árbol.
        """
        self._variedad = str(variedad)

# ================================================================================
# ARCHIVO 8/9: tipo_aceituna.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/tipo_aceituna.py
# ================================================================================

from __future__ import annotations
from enum import Enum


class TipoAceituna(Enum):
    """
    Enumeración que representa los tipos de aceituna disponibles para un Olivo.

    Valores:
        ARBEQUINA: variedad Arbequina
        PICUAL: variedad Picual
        MANZANILLA: variedad Manzanilla
    """
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

# ================================================================================
# ARCHIVO 9/9: zanahoria.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/zanahoria.py
# ================================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Zanahoria(Hortaliza):
    """
    Hortaliza Zanahoria.

    Atributos:
        _baby_carrot (bool): Indica si es tipo "baby carrot".
    """

    def __init__(self, baby_carrot: bool) -> None:
        """
        Inicializa una Zanahoria con valores de agua, superficie e invernadero.

        Args:
            baby_carrot (bool): True si es baby carrot, False si no.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_ZANAHORIA),
            superficie=float(SUPERFICIE_ZANAHORIA),
            invernadero=False,
        )
        self._baby_carrot = bool(baby_carrot)

    def is_baby_carrot(self) -> bool:
        """Devuelve True si es baby carrot, False si no."""
        return bool(self._baby_carrot)

    def set_baby_carrot(self, valor: bool) -> None:
        """Establece si la zanahoria es baby carrot."""
        self._baby_carrot = bool(valor)

