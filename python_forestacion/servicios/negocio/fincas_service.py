from __future__ import annotations
from typing import Dict, Optional, Type, TypeVar, List

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.negocio.paquete import Paquete

T = TypeVar("T")

class FincasService:
    """Service de alto nivel para múltiples fincas (registros)."""
    def __init__(self) -> None:
        self._fincas: Dict[int, RegistroForestal] = {}

    def add_finca(self, registro: RegistroForestal) -> None:
        self._fincas[registro.get_id_padron()] = registro

    def buscar_finca(self, id_padron: int) -> Optional[RegistroForestal]:
        return self._fincas.get(id_padron)

    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        reg = self.buscar_finca(id_padron)
        if not reg:
            print(f"[WARN] Finca {id_padron} no encontrada (fumigar).")
            return
        print(f"Fumigando plantacion con: {plaguicida}")

    def cosechar_yempaquetar(self, tipo: Type[T]) -> Paquete[T]:
        """Remueve de TODAS las fincas los cultivos del tipo dado y los empaqueta."""
        recolectados: List[T] = []
        for reg in self._fincas.values():
            plantacion = reg.get_plantacion()
            removidos = plantacion.remove_cultivos_por_tipo(tipo)
            recolectados.extend(removidos)  
        print(f"\nCOSECHANDO {len(recolectados)} unidades de {tipo}")
        return Paquete[T](recolectados)
    
"""
    Servicio de alto nivel para la gestión de múltiples fincas (registros forestales).

    Permite:
    - Añadir y buscar fincas por su padrón catastral.
    - Ejecutar operaciones sobre las plantaciones, como fumigar o cosechar.
    - Empaquetar cosechas por tipo de cultivo.

    Atributos:
        _fincas (Dict[int, RegistroForestal]): Diccionario que mapea
            el ID del padrón a un registro forestal.

    Métodos:
        __init__()
            Inicializa el servicio con un diccionario vacío de fincas.

        add_finca(registro: RegistroForestal) -> None
            Agrega un registro forestal al servicio usando su ID de padrón como clave.

        buscar_finca(id_padron: int) -> Optional[RegistroForestal]
            Busca y retorna un registro por su ID de padrón.
            Retorna None si no existe.

        fumigar(id_padron: int, plaguicida: str) -> None
            Aplica fumigación a la plantación de la finca indicada.
            Muestra un mensaje de advertencia si la finca no se encuentra.

        cosechar_yempaquetar(tipo: Type[T]) -> Paquete[T]
            Recolecta todos los cultivos de tipo `tipo` de todas las fincas,
            los remueve de las plantaciones y devuelve un `Paquete` con ellos.
            Imprime la cantidad cosechada.
    """