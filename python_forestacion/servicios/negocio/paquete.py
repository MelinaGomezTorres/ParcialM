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