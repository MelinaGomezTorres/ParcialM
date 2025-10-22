"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/patrones/observer
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: observable.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/observable.py
# ================================================================================

from __future__ import annotations
from typing import Generic, List, TypeVar
from threading import Lock
from abc import ABC

from .observer import Observer

T = TypeVar("T")

class Observable(Generic[T], ABC):
    """Sujeto observable genérico tipo-seguro (thread-safe).

    Esta clase permite que múltiples observadores se suscriban y reciban notificaciones
    de eventos publicados. Es segura para uso concurrente mediante un lock.

    Attributes:
        _observadores (List[Observer[T]]): Lista de observadores suscritos.
        _lock (Lock): Mutex para operaciones thread-safe.
    """
    def __init__(self) -> None:
        """Inicializa el Observable con lista vacía de observadores y un lock."""
        self._observadores: List[Observer[T]] = []
        self._lock = Lock()

    def agregar_observador(self, observador: Observer[T]) -> None:
        """Agrega un observador a la lista si no estaba suscrito.

        Args:
            observador (Observer[T]): Instancia que será notificada de eventos.
        """
        with self._lock:
            if observador not in self._observadores:
                self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Elimina un observador de la lista si estaba suscrito.

        Args:
            observador (Observer[T]): Instancia a eliminar.
        """
        with self._lock:
            if observador in self._observadores:
                self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """Notifica a todos los observadores suscritos sobre un evento.

        Se realiza una copia defensiva de la lista para evitar errores si la lista
        se modifica durante la notificación.

        Args:
            evento (T): Evento o dato que se quiere comunicar a los observadores.
        """
        with self._lock:
            snapshot = list(self._observadores)
        for obs in snapshot:
            obs.actualizar(evento)

# ================================================================================
# ARCHIVO 3/3: observer.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/observer.py
# ================================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")

class Observer(Generic[T], ABC):
    """Interfaz genérica para un Observer (observador) tipo-seguro.

    Los observadores implementan esta interfaz para recibir notificaciones de eventos
    publicados por un Observable. La tipificación genérica permite que los eventos sean
    de un tipo específico y conocido.
    """
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """Recibe la notificación de un evento publicado por un Observable.

        Este método debe ser implementado por las subclases concretas.

        Args:
            evento (T): Evento o dato publicado por el Observable.
        """
        raise NotImplementedError

