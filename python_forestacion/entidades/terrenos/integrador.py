"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/plantacion.py
# ================================================================================

from __future__ import annotations


from typing import List, Type, TYPE_CHECKING


from python_forestacion.constantes import AGUA_INICIAL_PLANTACION

if TYPE_CHECKING:
    
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.personal.trabajador import Trabajador


class Plantacion:
    """
    Representa una plantación con superficie, agua, cultivos y trabajadores.

    Atributos:
        _nombre (str): Nombre identificador de la plantación.
        _superficie_total (float): Superficie total disponible en m².
        _agua_disponible (int): Litros de agua disponibles para riego.
        _cultivos (List[Cultivo]): Lista de cultivos plantados.
        _trabajadores (List[Trabajador]): Lista de trabajadores asignados.
    """


    def __init__(self, nombre: str, superficie: float, agua: int = AGUA_INICIAL_PLANTACION) -> None:
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre de la plantación no puede ser nulo/vacío.")
        if superficie <= 0:
            raise ValueError("La superficie de la plantación debe ser mayor a cero.")
        if agua < 0:
            raise ValueError("El agua disponible no puede ser negativa.")

        self._nombre: str = nombre
        self._superficie_total: float = float(superficie)
        self._agua_disponible: int = int(agua)
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []

    
    
    def get_nombre(self) -> str:
        return self._nombre
    """Devuelve el nombre de la plantación."""
    
    def set_nombre(self, nombre: str) -> None:
        """Actualiza el nombre de la plantación."""
        if not nombre:
            raise ValueError("El nombre no puede ser vacío.")
        self._nombre = nombre

   
    
    def get_superficie_total(self) -> float:
        """Devuelve la superficie total de la plantación."""
        return self._superficie_total

    def set_superficie_total(self, superficie: float) -> None:
        """Actualiza la superficie total, validando que no sea menor a la ocupada."""
        if superficie <= 0:
            raise ValueError("La superficie total debe ser > 0.")
        
        if superficie < self.get_superficie_ocupada():
            raise ValueError("La nueva superficie es menor a la ya ocupada por cultivos.")
        self._superficie_total = float(superficie)

    def get_superficie_ocupada(self) -> float:
        """Suma de la superficie de todos los cultivos."""
        return sum(c.get_superficie() for c in self._cultivos)

    def get_superficie_disponible(self) -> float:
        """Calcula la superficie disponible restante."""
        return self._superficie_total - self.get_superficie_ocupada()

 
    def get_agua_disponible(self) -> int:
        """Devuelve los litros de agua disponibles para riego."""
        return self._agua_disponible

    def set_agua_disponible(self, litros: int) -> None:
        """Actualiza el agua disponible para la plantación."""
        if litros < 0:
            raise ValueError("El agua disponible no puede ser negativa.")
        self._agua_disponible = int(litros)

   
    def get_cultivos(self) -> List['Cultivo']:
        """Devuelve una copia defensiva de la lista de cultivos."""
        return list(self._cultivos)

    def add_cultivo(self, cultivo: 'Cultivo') -> None:
        """Agrega un cultivo (no valida superficie aquí: lo hace el servicio)."""
        self._cultivos.append(cultivo)

    def add_cultivos(self, cultivos: List['Cultivo']) -> None:
        self._cultivos.extend(cultivos)
        """Agrega varios cultivos a la plantación."""

    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """Alias de add_cultivo."""
        self.add_cultivo(cultivo)

    def agregar_cultivos(self, cultivos: List['Cultivo']) -> None:
        """Alias de add_cultivos."""
        self.add_cultivos(cultivos)

    def remove_cultivo(self, cultivo: 'Cultivo') -> None:
        """Elimina una instancia concreta de cultivo si existe."""
        try:
            self._cultivos.remove(cultivo)
        except ValueError:
            pass  

    def remove_cultivos_por_tipo(self, tipo: Type['Cultivo']) -> List['Cultivo']:
        """Elimina todos los cultivos de un tipo y devuelve los removidos (útil para cosecha)."""
        removidos: List['Cultivo'] = [c for c in self._cultivos if isinstance(c, tipo)]
        self._cultivos = [c for c in self._cultivos if not isinstance(c, tipo)]
        return removidos


    def set_trabajadores(self, trabajadores: List['Trabajador']) -> None:
        """Reemplaza la lista de trabajadores (defensive copy)."""
        self._trabajadores = list(trabajadores)

    def get_trabajadores(self) -> List['Trabajador']:
        """Devuelve una copia defensiva de la lista de trabajadores."""
        return list(self._trabajadores)

    def __repr__(self) -> str:
        return (
            f"Plantacion(nombre={self._nombre!r}, sup_total={self._superficie_total}, "
            f"agua={self._agua_disponible}, cultivos={len(self._cultivos)}, "
            f"trabajadores={len(self._trabajadores)})"
        )

# ================================================================================
# ARCHIVO 3/4: registro_forestal.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/registro_forestal.py
# ================================================================================

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestal:
    """
    Registro que vincula una Tierra con su Plantación, Propietario y Avalúo.

    Atributos:
        _id_padron (int): Identificador único del padrón.
        _tierra (Tierra): Referencia a la tierra registrada.
        _plantacion (Plantacion): Referencia a la plantación asociada.
        _propietario (str): Nombre del propietario.
        _avaluo (float): Avalúo económico de la propiedad.
    """
    def __init__(self, id_padron: int, tierra: "Tierra", plantacion: "Plantacion", propietario: str, avaluo: float) -> None:
        if id_padron <= 0:
            raise ValueError("id_padron debe ser > 0")
        if avaluo <= 0:
            raise ValueError("avaluo debe ser > 0")
        self._id_padron = int(id_padron)
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = str(propietario)
        self._avaluo = float(avaluo)

    def get_id_padron(self) -> int:
        """Devuelve el identificador del padrón."""
        return int(self._id_padron)

    def get_tierra(self) -> "Tierra":
        """Devuelve la tierra asociada al registro."""
        return self._tierra

    def get_plantacion(self) -> "Plantacion":
        """Devuelve la plantación asociada al registro."""
        return self._plantacion

    def get_propietario(self) -> str:
        """Devuelve el nombre del propietario."""
        return str(self._propietario)

    def get_avaluo(self) -> float:
        """Devuelve el avalúo económico de la propiedad."""
        return float(self._avaluo)

# ================================================================================
# ARCHIVO 4/4: tierra.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/tierra.py
# ================================================================================

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class Tierra:
    """
    Representa un terreno catastral con una plantación asociada.

    Atributos:
        _id_padron_catastral (int): Identificador único catastral.
        _superficie (float): Superficie del terreno en m².
        _domicilio (str): Dirección del terreno.
        _finca (Plantacion): Plantación asociada al terreno.
    """

    def __init__(self, id_padron_catastral: int, superficie: float, domicilio: str, finca: "Plantacion") -> None:
        if id_padron_catastral <= 0:
            raise ValueError("id_padron_catastral debe ser > 0")
        if superficie <= 0:
            raise ValueError("superficie debe ser > 0")
        self._id_padron_catastral = int(id_padron_catastral)
        self._superficie = float(superficie)
        self._domicilio = str(domicilio)
        self._finca = finca

    def get_id_padron_catastral(self) -> int:
        """Devuelve el id del padrón catastral."""
        return int(self._id_padron_catastral)

    def get_superficie(self) -> float:
        """Devuelve la superficie del terreno."""
        return float(self._superficie)

    def set_superficie(self, superficie: float) -> None:
        """Actualiza la superficie del terreno."""
        if superficie <= 0:
            raise ValueError("superficie debe ser > 0")
        self._superficie = float(superficie)

    def get_domicilio(self) -> str:
        """Devuelve el domicilio del terreno."""
        return str(self._domicilio)

    def set_domicilio(self, domicilio: str) -> None:
        """Actualiza el domicilio del terreno."""
        self._domicilio = str(domicilio)

    def get_finca(self) -> "Plantacion":
        """Devuelve la plantación asociada al terreno."""
        return self._finca

    def set_finca(self, finca: "Plantacion") -> None:
        """Actualiza la plantación asociada al terreno."""
        self._finca = finca

