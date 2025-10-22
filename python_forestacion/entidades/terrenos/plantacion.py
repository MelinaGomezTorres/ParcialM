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