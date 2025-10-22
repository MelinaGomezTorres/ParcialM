"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: fincas_service.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio/fincas_service.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/3: paquete.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio/paquete.py
# ================================================================================

from __future__ import annotations
from typing import Generic, TypeVar, List

T = TypeVar("T")

class Paquete(Generic[T]):
    """
    Caja genérica tipo-segura para empaquetado de cosecha.

    Cada instancia de Paquete almacena una lista de items del mismo tipo `T`.
    Mantiene un contador de paquetes para asignar un ID único automáticamente.

    Atributos:
        _id (int): Identificador único del paquete.
        _items (List[T]): Lista de elementos empaquetados.
        _contador (int, class-level): Contador de paquetes creados.

    Métodos:
        __init__(items: List[T])
            Crea un nuevo paquete con los elementos proporcionados.
            Asigna un ID único automáticamente.
        
        get_id() -> int
            Retorna el ID único del paquete.
        
        get_items() -> List[T]
            Retorna una copia de la lista de elementos dentro del paquete.
        
        cantidad() -> int
            Retorna la cantidad de elementos contenidos en el paquete.
        
        mostrar_contenido_caja() -> None
            Imprime información resumida del paquete:
            - Tipo de elementos
            - Cantidad de elementos
            - ID del paquete
            Indica si la caja está vacía.
    """
    _contador = 0

    def __init__(self, items: List[T]) -> None:
        Paquete._contador += 1
        self._id = Paquete._contador
        self._items: List[T] = list(items)

    def get_id(self) -> int:
        return self._id

    def get_items(self) -> List[T]:
        return list(self._items)

    def cantidad(self) -> int:
        return len(self._items)

    def mostrar_contenido_caja(self) -> None:
        print("\nContenido de la caja:")
        if not self._items:
            print("  (vacía)")
            return
        tipo = type(self._items[0]).__name__
        print(f"  Tipo: {tipo}")
        print(f"  Cantidad: {len(self._items)}")
        print(f"  ID Paquete: {self._id}")

